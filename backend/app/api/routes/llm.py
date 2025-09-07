from fastapi import APIRouter, Depends, HTTPException
from ...services.document_service import DocumentService
from ...services.llm_service import LLMService
from ...deps import get_document_service, get_llm_service
from ...core.config import settings

router = APIRouter(tags=["llm"])


@router.post("/documents/{doc_id}/summary")
def summarize_document(
    doc_id: str,
    bullets: int = 5,
    docs: DocumentService = Depends(get_document_service),
    llm: LLMService = Depends(get_llm_service),
):
    text = docs.get_text(doc_id)
    if text is None:
        raise HTTPException(status_code=404, detail="Document not found")
    try:
        summary = llm.summarize_text(text, bullets=bullets)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    return {"doc_id": doc_id, "summary": summary}


@router.get("/llm/status")
def llm_status():
    provider = settings.LLM_PROVIDER
    model = settings.LLM_MODEL
    enabled = settings.LLM_ENABLED
    if not provider:
        has_key = False
        missing = "LLM_PROVIDER (must be 'groq')"
    elif provider.lower() == "groq":
        has_key = bool(settings.GROQ_API_KEY)
        missing = None if has_key else "GROQ_API_KEY"
    else:
        has_key = False
        missing = f"Unsupported provider: {provider} (only 'groq' is supported)"
    has_model = bool(model) or bool(settings.LLM_FALLBACK_MODELS)
    if not has_model and not missing:
        missing = "LLM_MODEL or LLM_FALLBACK_MODELS"
    return {
        "provider": provider,
        "model": model,
        "fallback_models": settings.LLM_FALLBACK_MODELS,
        "enabled": enabled,
        "configured": has_key and has_model,
        "missing": missing,
    }
