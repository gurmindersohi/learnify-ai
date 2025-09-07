from fastapi import APIRouter, UploadFile, File, HTTPException, Depends, status
from ...services.document_service import DocumentService
from ...deps import get_document_service

router = APIRouter(tags=["upload"])


@router.post("/upload/pdf")
async def upload_pdf(
    file: UploadFile = File(...),
    svc: DocumentService = Depends(get_document_service),
):
    if file.content_type not in ("application/pdf", "application/octet-stream"):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Only PDF files are supported")
    content = await file.read()
    try:
        return svc.create_from_pdf(filename=file.filename, data=content)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Failed to read PDF: {e}")

