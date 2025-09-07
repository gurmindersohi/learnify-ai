import uuid
from typing import Dict
from .db import db
from ..models.domain import DocumentModel


class DocumentRepository:
    def create(self, title: str, text: str, meta: Dict) -> DocumentModel:
        did = str(uuid.uuid4())
        doc = DocumentModel(id=did, title=title, text=text, meta=meta)
        db.documents[did] = doc
        return doc

    from typing import Optional

    def get(self, doc_id: str) -> Optional[DocumentModel]:
        return db.documents.get(doc_id)
