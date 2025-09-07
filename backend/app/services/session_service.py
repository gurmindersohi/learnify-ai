from typing import List, Optional
from ..repositories.session_repo import SessionRepository
from ..repositories.question_repo import QuestionRepository
from ..schemas.session import Session, AttemptResponse
from ..utils.mappers import session_to_schema, question_to_public


class SessionService:
    def __init__(self, sessions: SessionRepository, questions: QuestionRepository):
        self.sessions = sessions
        self.questions = questions

    def start(self, user_id: str, course_id: str, mode: str, topic_ids: List[str], total: int) -> Session:
        qs = self.questions.sample_questions(course_id, topic_ids[0] if topic_ids else None, total)
        sess = self.sessions.create(user_id=user_id, course_id=course_id, mode=mode, question_ids=[q.id for q in qs])
        return session_to_schema(sess)

    def get(self, session_id: str) -> Optional[Session]:
        s = self.sessions.get(session_id)
        if not s:
            return None
        return session_to_schema(s)

    def submit_attempt(self, session_id: str, question_id: str, answer: str) -> Optional[AttemptResponse]:
        s = self.sessions.get(session_id)
        q = self.questions.get(question_id)
        if not s or not q:
            return None
        correct = answer == q.answer
        self.sessions.add_attempt(session_id, {"question_id": question_id, "answer": answer, "correct": correct, "time_ms": 0})
        qp = question_to_public(q)
        return AttemptResponse(correct=correct, rationale=q.rationale or "", question=qp)
