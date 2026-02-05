from dataclasses import dataclass, field
from uuid import uuid4


@dataclass
class UserRecord:
    id: str
    email: str
    password_hash: str
    level: int = 1
    points: int = 0
    progress_percent: float = 0.0
    subscription_tier: str = "free"
    role: str = "user"


@dataclass
class QuestionRecord:
    id: str
    topic: str
    difficulty: int
    prompt: str
    options: list[str]
    answer_index: int
    explanation: str


@dataclass
class DataStore:
    users: dict[str, UserRecord] = field(default_factory=dict)
    users_by_email: dict[str, str] = field(default_factory=dict)
    domains: set[str] = field(default_factory=lambda: {"NEET", "JEE", "Cybersecurity"})
    courses: dict[str, str] = field(default_factory=lambda: {
        "Biology Basics": "NEET",
        "Physics Fundamentals": "JEE",
        "Security Essentials": "Cybersecurity",
    })
    topics: dict[str, str] = field(default_factory=lambda: {
        "Cell Biology": "Biology Basics",
        "Kinematics": "Physics Fundamentals",
        "Network Security": "Security Essentials",
    })
    questions: dict[str, QuestionRecord] = field(default_factory=dict)
    user_difficulty: dict[tuple[str, str], int] = field(default_factory=dict)

    def create_user(self, email: str, password_hash: str, role: str = "user") -> UserRecord:
        user_id = str(uuid4())
        user = UserRecord(id=user_id, email=email, password_hash=password_hash, role=role)
        self.users[user_id] = user
        self.users_by_email[email] = user_id
        return user


store = DataStore()


def seed_questions() -> None:
    if store.questions:
        return
    samples = [
        ("Cell Biology", 1, "What is the powerhouse of the cell?", ["Nucleus", "Mitochondria", "Ribosome", "Golgi"], 1, "Mitochondria generate ATP for energy."),
        ("Kinematics", 1, "SI unit of velocity?", ["m/s", "m", "s", "N"], 0, "Velocity is displacement per unit time, unit m/s."),
        ("Network Security", 1, "What does firewall primarily do?", ["Encrypts data", "Blocks unauthorized traffic", "Stores backups", "Detects plagiarism"], 1, "Firewalls filter network traffic using rules."),
        ("Network Security", 2, "Which protocol secures web traffic?", ["HTTP", "FTP", "SSH", "HTTPS"], 3, "HTTPS uses TLS to secure web sessions."),
    ]
    for topic, diff, prompt, options, answer, explanation in samples:
        qid = str(uuid4())
        store.questions[qid] = QuestionRecord(
            id=qid,
            topic=topic,
            difficulty=diff,
            prompt=prompt,
            options=options,
            answer_index=answer,
            explanation=explanation,
        )


seed_questions()
