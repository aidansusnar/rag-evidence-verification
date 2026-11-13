"""Local PDF-to-page extraction, independent of benchmark questions and labels."""

from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path

import pymupdf


@dataclass(frozen=True)
class PageRecord:
    """Raw page text and provenance; page_index is zero-based, not a printed label."""

    document_id: str
    source_filename: str
    source_sha256: str
    page_index: int
    page_label: str
    text: str
    parser: str
    parser_version: str


class PDFExtractionError(RuntimeError):
    """A PDF could not be fully extracted; no partial result is returned."""


def extract_pdf(path: str | Path, *, document_id: str) -> list[PageRecord]:
    """Extract every page in source order, including pages with empty text.

    The caller supplies a stable document ID (for example, AMD_2022_10K).
    Embedded PDF labels are retained separately from page indexes; labels are
    not inferred from visible text. No OCR, normalization or chunking is done.
    Missing/unreadable files retain their standard OSError exceptions. Invalid,
    encrypted or failed PDF extraction raises PDFExtractionError. Source bytes
    are read once so the checksum describes exactly the extracted document.
    """
    if not isinstance(document_id, str) or not document_id.strip():
        raise ValueError("document_id must be a nonempty string")

    source = Path(path)
    content = source.read_bytes()
    checksum = sha256(content).hexdigest()
    page_index = None
    try:
        with pymupdf.open(stream=content, filetype="pdf") as document:
            if document.needs_pass:
                raise PDFExtractionError("Password-protected PDFs are not supported")
            pages = []
            for page_index, page in enumerate(document):
                pages.append(PageRecord(
                    document_id=document_id,
                    source_filename=source.name,
                    source_sha256=checksum,
                    page_index=page_index,
                    page_label=page.get_label(),
                    text=page.get_text("text", sort=False),
                    parser="PyMuPDF",
                    parser_version=pymupdf.VersionBind,
                ))
            return pages
    except PDFExtractionError:
        raise
    except (RuntimeError, ValueError, OSError) as exc:
        location = "opening PDF" if page_index is None else f"extracting page index {page_index}"
        raise PDFExtractionError(f"Failed while {location}") from exc
