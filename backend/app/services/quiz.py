from app.repositories.in_memory import store, QuestionRecord


def get_question_for_user(user_id: str, topic: str) -> QuestionRecord | None:
    difficulty = store.user_difficulty.get((user_id, topic), 1)
    candidates = [q for q in store.questions.values() if q.topic == topic and q.difficulty == difficulty]
    if not candidates:
        candidates = [q for q in store.questions.values() if q.topic == topic]
    return candidates[0] if candidates else None


def evaluate_answer(user_id: str, question: QuestionRecord, selected_index: int) -> dict:
    user = store.users[user_id]
    correct = question.answer_index == selected_index
    key = (user_id, question.topic)
    current_difficulty = store.user_difficulty.get(key, 1)

    if correct:
        next_difficulty = min(5, current_difficulty + 1)
        awarded = question.difficulty * 10
    else:
        next_difficulty = max(1, current_difficulty - 1)
        awarded = 0

    store.user_difficulty[key] = next_difficulty
    user.points += awarded
    user.level = max(1, (user.points // 100) + 1)
    user.progress_percent = float(min(100, user.points % 100))

    return {
        "correct": correct,
        "explanation": question.explanation,
        "next_difficulty": next_difficulty,
        "awarded_points": awarded,
        "level": user.level,
        "progress_percent": user.progress_percent,
    }
