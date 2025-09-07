import time
from typing import List
from .db import db
from ..models.domain import FlashcardModel


class FlashcardRepository:
    def due(self, course_id: str, limit: int = 10) -> List[FlashcardModel]:
        now = time.time()
        due = [f for f in db.flashcards.values() if f.course_id == course_id and f.due_at <= now]
        return due[:limit]

