from fastapi import APIRouter, Depends, Query
from typing import Optional
from ...services.question_service import QuestionService
from ...deps import get_question_service

router = APIRouter(tags=["questions"])


@router.get("/questions")
def get_questions(
    course_id: str,
    topic_id: Optional[str] = None,
    limit: int = Query(10, ge=1, le=50),
    svc: QuestionService = Depends(get_question_service),
):
    return svc.sample_questions(course_id=course_id, topic_id=topic_id, limit=limit)

