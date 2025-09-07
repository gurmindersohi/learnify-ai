import random
from typing import List, Optional
from .db import db
from ..models.domain import QuestionModel


class QuestionRepository:
    def sample_questions(self, course_id: str, topic_id: Optional[str], limit: int) -> List[QuestionModel]:
        items = [q for q in db.questions.values() if q.course_id == course_id]
        if topic_id:
            items = [q for q in items if q.topic_id == topic_id]
        random.shuffle(items)
        return items[:limit]

    def get(self, question_id: str) -> Optional[QuestionModel]:
        return db.questions.get(question_id)

