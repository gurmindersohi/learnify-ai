from fastapi import APIRouter, Depends
from ...services.flashcard_service import FlashcardService
from ...deps import get_flashcard_service

router = APIRouter(tags=["flashcards"])


@router.get("/flashcards/due")
def get_due(user_id: str = "demo", course_id: str = "java", svc: FlashcardService = Depends(get_flashcard_service)):
    # user_id is currently unused in the in-memory implementation
    return svc.due(course_id)

