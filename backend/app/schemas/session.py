from pydantic import BaseModel
from typing import List, Optional
from .question import QuestionPublic


class StartSessionRequest(BaseModel):
    user_id: str = "demo"
    course_id: str
    mode: str  # "test" | "flashcards"
    topic_ids: Optional[List[str]] = None
    total: int = 10


class Session(BaseModel):
    id: str
    user_id: str
    course_id: str
    mode: str
    questions: List[str]
    status: str


class SubmitAttemptRequest(BaseModel):
    session_id: str
    question_id: str
    answer: str


class AttemptResponse(BaseModel):
    correct: bool
    rationale: str
    question: QuestionPublic

