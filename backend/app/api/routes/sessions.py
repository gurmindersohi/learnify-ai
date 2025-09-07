from fastapi import APIRouter, Depends, HTTPException
from ...services.session_service import SessionService
from ...deps import get_session_service
from ...schemas.session import StartSessionRequest, SubmitAttemptRequest

router = APIRouter(tags=["sessions"])


@router.post("/sessions")
def start_session(payload: StartSessionRequest, svc: SessionService = Depends(get_session_service)):
    return svc.start(
        user_id=payload.user_id,
        course_id=payload.course_id,
        mode=payload.mode,
        topic_ids=payload.topic_ids or [],
        total=payload.total,
    )


@router.get("/sessions/{session_id}")
def get_session(session_id: str, svc: SessionService = Depends(get_session_service)):
    s = svc.get(session_id)
    if not s:
        raise HTTPException(status_code=404, detail="Session not found")
    return s


@router.post("/sessions/attempt")
def submit_attempt(payload: SubmitAttemptRequest, svc: SessionService = Depends(get_session_service)):
    r = svc.submit_attempt(payload.session_id, payload.question_id, payload.answer)
    if not r:
        raise HTTPException(status_code=404, detail="Session or question not found")
    return r

