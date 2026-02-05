from dataclasses import dataclass
from typing import Literal

Tier = Literal["free", "paid"]
Role = Literal["user", "admin"]


@dataclass
class TokenResponse:
    access_token: str
    token_type: str = "bearer"


@dataclass
class QuizQuestion:
    id: str
    topic: str
    difficulty: int
    prompt: str
    options: list[str]


@dataclass
class QuizAnswerResponse:
    correct: bool
    explanation: str
    next_difficulty: int
    awarded_points: int
    level: int
    progress_percent: float
