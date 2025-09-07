from fastapi import Depends
from .repositories.course_repo import CourseRepository
from .repositories.question_repo import QuestionRepository
from .repositories.session_repo import SessionRepository
from .repositories.flashcard_repo import FlashcardRepository
from .repositories.document_repo import DocumentRepository
from .services.course_service import CourseService
from .services.question_service import QuestionService
from .services.session_service import SessionService
from .services.flashcard_service import FlashcardService
from .services.document_service import DocumentService
from .services.llm_service import LLMService


def get_course_service() -> CourseService:
    return CourseService(CourseRepository())


def get_question_service() -> QuestionService:
    return QuestionService(QuestionRepository())


def get_session_service(
    questions: QuestionService = Depends(get_question_service),
):
    # SessionService expects repositories; pass concrete repos
    return SessionService(SessionRepository(), QuestionRepository())


def get_flashcard_service() -> FlashcardService:
    return FlashcardService(FlashcardRepository())


def get_document_service() -> DocumentService:
    return DocumentService(DocumentRepository())


def get_llm_service() -> LLMService:
    return LLMService()
