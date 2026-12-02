"""Pipeline A, step 1: read trusted source documents from data/raw/."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from src.paths import RAW_DOCS_DIR


@dataclass
class SourceDocument:
    file: str  # file name, used later in citations
    text: str


def load_documents(folder: Path = RAW_DOCS_DIR) -> list[SourceDocument]:
    """Read every markdown file in `folder`.

    Week 1 only needs markdown. Add PDF/DOCX loaders here later if needed."""
    return [
        SourceDocument(file=path.name, text=path.read_text(encoding="utf-8"))
        for path in sorted(folder.glob("*.md"))
    ]
