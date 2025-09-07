from pydantic import BaseModel
from typing import List, Optional


class QuestionOption(BaseModel):
    id: str
    text: str


class QuestionPublic(BaseModel):
    id: str
    course_id: str
    topic_id: str
    type: str
    stem: str
    options: List[QuestionOption]
    difficulty: Optional[int] = None
    rationale: Optional[str] = None

