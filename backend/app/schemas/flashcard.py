from pydantic import BaseModel


class Flashcard(BaseModel):
    id: str
    course_id: str
    topic_id: str
    front: str
    back: str
    due_at: float

