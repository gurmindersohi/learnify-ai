from dataclasses import dataclass, field
from typing import List, Optional, Dict


@dataclass
class TopicModel:
    id: str
    name: str


@dataclass
class CourseModel:
    id: str
    title: str
    topics: List[TopicModel] = field(default_factory=list)


@dataclass
class QuestionOptionModel:
    id: str
    text: str
    is_correct: bool = False


@dataclass
class QuestionModel:
    id: str
    course_id: str
    topic_id: str
    type: str
    stem: str
    options: List[QuestionOptionModel]
    answer: str
    rationale: Optional[str] = None
    difficulty: Optional[int] = None


@dataclass
class FlashcardModel:
    id: str
    course_id: str
    topic_id: str
    front: str
    back: str
    due_at: float


@dataclass
class SessionModel:
    id: str
    user_id: str
    course_id: str
    mode: str
    questions: List[str]
    attempts: List[Dict]
    created_at: float
    status: str


@dataclass
class DocumentModel:
    id: str
    title: str
    text: str
    meta: Dict

