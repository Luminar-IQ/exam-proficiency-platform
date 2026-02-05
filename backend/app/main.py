from uuid import uuid4

from app.api.deps import AuthError, get_current_user, require_admin
from app.core.security import create_access_token, hash_password, verify_password
from app.models.schemas import QuizAnswerResponse, QuizQuestion, TokenResponse
from app.repositories.in_memory import QuestionRecord, UserRecord, store
from app.services.ai_client import ai_client
from app.services.quiz import evaluate_answer, get_question_for_user


class BackendApp:
    def health(self) -> dict:
        return {"status": "ok"}

    def register(self, email: str, password: str) -> TokenResponse:
        normalized_email = self._normalize_email(email)
        self._validate_password(password)

        if normalized_email in store.users_by_email:
            raise ValueError("Email already exists")

        user = store.create_user(normalized_email, hash_password(password))
        return TokenResponse(access_token=create_access_token(user.id))

    def login(self, email: str, password: str) -> TokenResponse:
        normalized_email = self._normalize_email(email)
        user_id = store.users_by_email.get(normalized_email)
        if not user_id:
            raise ValueError("Invalid credentials")

        user = store.users[user_id]
        if not verify_password(password, user.password_hash):
            raise ValueError("Invalid credentials")
        return TokenResponse(access_token=create_access_token(user.id))

    def me(self, token: str) -> dict:
        user = self._safe_get_current_user(token)
        return self._public_user_payload(user)

    def update_subscription(self, token: str, tier: str) -> dict:
        user = self._safe_get_current_user(token)
        if tier not in {"free", "paid"}:
            raise ValueError("Invalid subscription tier")
        user.subscription_tier = tier
        return self._public_user_payload(user)

    def catalog(self) -> dict:
        return {"domains": sorted(store.domains), "courses": store.courses, "topics": store.topics}

    def quiz_start(self, token: str, topic: str) -> QuizQuestion:
        user = self._safe_get_current_user(token)
        question = get_question_for_user(user.id, topic)
        if not question:
            raise ValueError("No questions for topic")
        return QuizQuestion(
            id=question.id,
            topic=question.topic,
            difficulty=question.difficulty,
            prompt=question.prompt,
            options=question.options,
        )

    def quiz_answer(self, token: str, question_id: str, selected_index: int) -> QuizAnswerResponse:
        user = self._safe_get_current_user(token)
        question = store.questions.get(question_id)
        if not question:
            raise ValueError("Question not found")
        if selected_index < 0 or selected_index >= len(question.options):
            raise ValueError("Invalid answer option")

        result = evaluate_answer(user.id, question, selected_index)
        if result["correct"]:
            ai_explanation = ai_client.explain(question.prompt, question.options[question.answer_index])
            result["explanation"] = f"{question.explanation} | AI Insight: {ai_explanation}"
        return QuizAnswerResponse(**result)

    def add_domain(self, token: str, name: str) -> dict:
        self._safe_require_admin(token)
        if not name.strip():
            raise ValueError("Domain name cannot be empty")
        store.domains.add(name.strip())
        return {"message": "Domain added", "domain": name.strip()}

    def add_course(self, token: str, domain: str, name: str) -> dict:
        self._safe_require_admin(token)
        if domain not in store.domains:
            raise ValueError("Domain not found")
        if not name.strip():
            raise ValueError("Course name cannot be empty")
        store.courses[name.strip()] = domain
        return {"message": "Course added", "course": name.strip()}

    def add_topic(self, token: str, course: str, name: str) -> dict:
        self._safe_require_admin(token)
        if course not in store.courses:
            raise ValueError("Course not found")
        if not name.strip():
            raise ValueError("Topic name cannot be empty")
        store.topics[name.strip()] = course
        return {"message": "Topic added", "topic": name.strip()}

    def add_question(
        self,
        token: str,
        topic: str,
        difficulty: int,
        prompt: str,
        options: list[str],
        answer_index: int,
        explanation: str,
    ) -> dict:
        self._safe_require_admin(token)
        if topic not in store.topics:
            raise ValueError("Topic not found")
        if difficulty < 1 or difficulty > 5:
            raise ValueError("Difficulty must be between 1 and 5")
        if len(options) < 2:
            raise ValueError("Question must include at least 2 options")
        if answer_index < 0 or answer_index >= len(options):
            raise ValueError("answer_index is out of range")

        question = QuestionRecord(
            id=uuid4().hex,
            topic=topic,
            difficulty=difficulty,
            prompt=prompt.strip(),
            options=options,
            answer_index=answer_index,
            explanation=explanation.strip(),
        )
        store.questions[question.id] = question
        return {"message": "Question added", "id": question.id}

    @staticmethod
    def _normalize_email(email: str) -> str:
        normalized = email.strip().lower()
        if not normalized or "@" not in normalized:
            raise ValueError("Invalid email")
        return normalized

    @staticmethod
    def _validate_password(password: str) -> None:
        if len(password) < 8:
            raise ValueError("Password must be at least 8 characters")

    @staticmethod
    def _public_user_payload(user: UserRecord) -> dict:
        return {
            "id": user.id,
            "email": user.email,
            "level": user.level,
            "points": user.points,
            "progress_percent": user.progress_percent,
            "subscription_tier": user.subscription_tier,
            "role": user.role,
        }

    @staticmethod
    def _safe_get_current_user(token: str) -> UserRecord:
        try:
            return get_current_user(token)
        except AuthError as exc:
            raise ValueError(str(exc)) from exc

    @staticmethod
    def _safe_require_admin(token: str) -> UserRecord:
        try:
            return require_admin(token)
        except AuthError as exc:
            raise ValueError(str(exc)) from exc


app = BackendApp()
