import io
from typing import Tuple
from pypdf import PdfReader


def extract_text_from_pdf_bytes(data: bytes) -> Tuple[str, int]:
    """Extracts text and returns (full_text, page_count)."""
    reader = PdfReader(io.BytesIO(data))
    texts = []
    for page in reader.pages:
        try:
            t = page.extract_text() or ""
        except Exception:
            t = ""
        texts.append(t)
    full_text = "\n".join(texts).strip()
    return full_text, len(reader.pages)

