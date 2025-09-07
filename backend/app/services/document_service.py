from typing import Dict, Optional
from ..repositories.document_repo import DocumentRepository
from ..schemas.document import UploadPdfResponse
from ..utils.pdf import extract_text_from_pdf_bytes


class DocumentService:
    def __init__(self, repo: DocumentRepository):
        self.repo = repo

    def create_from_text(self, title: str, text: str, meta: Dict) -> UploadPdfResponse:
        doc = self.repo.create(title=title, text=text, meta=meta)
        return UploadPdfResponse(
            doc_id=doc.id,
            title=doc.title,
            pages=int(meta.get("pages", 0)),
            chars=len(text),
            preview=text[:1000],
        )

    def create_from_pdf(self, filename: str, data: bytes) -> UploadPdfResponse:
        text, pages = extract_text_from_pdf_bytes(data)
        return self.create_from_text(title=filename, text=text, meta={"pages": pages})

    def get_text(self, doc_id: str) -> Optional[str]:
        doc = self.repo.get(doc_id)
        return doc.text if doc else None
