from pydantic import BaseModel
from typing import Optional, Dict


class Document(BaseModel):
    id: str
    title: str
    text: str
    meta: Optional[Dict] = None


class UploadPdfResponse(BaseModel):
    doc_id: str
    title: str
    pages: int
    chars: int
    preview: str

