from typing import List
from ..repositories.flashcard_repo import FlashcardRepository
from ..schemas.flashcard import Flashcard
from ..utils.mappers import flashcard_to_schema


class FlashcardService:
    def __init__(self, repo: FlashcardRepository):
        self.repo = repo

    def due(self, course_id: str, limit: int = 10) -> List[Flashcard]:
        items = self.repo.due(course_id, limit)
        return [flashcard_to_schema(f) for f in items]
