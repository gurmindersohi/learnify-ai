from typing import List, Optional
from ..repositories.question_repo import QuestionRepository
from ..schemas.question import QuestionPublic
from ..utils.mappers import question_to_public


class QuestionService:
    def __init__(self, repo: QuestionRepository):
        self.repo = repo

    def sample_questions(self, course_id: str, topic_id: Optional[str], limit: int) -> List[QuestionPublic]:
        items = self.repo.sample_questions(course_id, topic_id, limit)
        return [question_to_public(i) for i in items]

    def get_public(self, question_id: str) -> Optional[QuestionPublic]:
        i = self.repo.get(question_id)
        if not i:
            return None
        return question_to_public(i)
