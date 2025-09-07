import time
import uuid
from typing import Optional, List
from .db import db
from ..models.domain import SessionModel


class SessionRepository:
    def create(self, user_id: str, course_id: str, mode: str, question_ids: List[str]) -> SessionModel:
        sid = str(uuid.uuid4())
        sess = SessionModel(
            id=sid,
            user_id=user_id,
            course_id=course_id,
            mode=mode,
            questions=question_ids,
            attempts=[],
            created_at=time.time(),
            status="active",
        )
        db.sessions[sid] = sess
        return sess

    def get(self, session_id: str) -> Optional[SessionModel]:
        return db.sessions.get(session_id)

    def add_attempt(self, session_id: str, record: dict) -> None:
        sess = db.sessions.get(session_id)
        if not sess:
            return
        sess.attempts.append(record)
