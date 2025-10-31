import io
import re
from typing import Optional

import pdfplumber


def extract_text_from_pdf(file_bytes: bytes) -> str:
    """Extract text from PDF bytes using pdfplumber. Returns plain extracted text.

    Args:
        file_bytes: PDF file content as bytes (e.g., Streamlit UploadedFile.read()).

    Returns:
        Extracted text (lowercased).
    """
    if not file_bytes:
        return ""

    text_pages = []
    with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
        for page in pdf.pages:
            try:
                page_text = page.extract_text() or ""
            except Exception:
                page_text = ""
            if page_text:
                text_pages.append(page_text)

    text = "\n".join(text_pages)
    # Minimal clean: normalize whitespace and lower
    text = re.sub(r"\s+", " ", text).strip().lower()
    return text


def clean_text(text: Optional[str]) -> str:
    """Basic cleanup used before TF-IDF: lowercasing and removing weird characters."""
    if not text:
        return ""
    t = text.lower()
    # Keep words and spaces; replace other with spaces
    t = re.sub(r"[^a-z0-9\s]", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    return t
import io
import re
from typing import Optional

import pdfplumber


def extract_text_from_pdf(file_bytes: bytes) -> str:
    """Extract text from PDF bytes using pdfplumber. Returns plain extracted text.

    Args:
        file_bytes: PDF file content as bytes (e.g., Streamlit UploadedFile.read()).

    Returns:
        Extracted text (lowercased).
    """
    if not file_bytes:
        return ""

    text_pages = []
    with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
        for page in pdf.pages:
            try:
                page_text = page.extract_text() or ""
            except Exception:
                page_text = ""
            if page_text:
                text_pages.append(page_text)

    text = "\n".join(text_pages)
    # Minimal clean: normalize whitespace and lower
    text = re.sub(r"\s+", " ", text).strip().lower()
    return text


def clean_text(text: Optional[str]) -> str:
    """Basic cleanup used before TF-IDF: lowercasing and removing weird characters."""
    if not text:
        return ""
    t = text.lower()
    # Keep words and spaces; replace other with spaces
    t = re.sub(r"[^a-z0-9\s]", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    return t
