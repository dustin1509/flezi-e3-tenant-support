"""Pipeline A, step 2: split documents into chunks that keep their source.

Every chunk must carry `file` and `section` metadata, otherwise the answer
cannot cite where a fact came from."""

from __future__ import annotations

from dataclasses import dataclass, field

from src.ingestion.loaders import SourceDocument


@dataclass
class Chunk:
    text: str
    metadata: dict[str, str] = field(default_factory=dict)  # {"file": ..., "section": ...}


def chunk_document(doc: SourceDocument) -> list[Chunk]:
    """Split one document into chunks, one per clause / heading.

    TODO(week-1):
      1. Split `doc.text` on markdown headings ("## 4.3 Late payment").
      2. Use the heading number or title as `section` (e.g. "4.3").
      3. Return a Chunk per section with metadata {"file": doc.file, "section": ...}.
      4. Skip empty sections. Keep the heading line inside the chunk text.
    Hint: splitting by heading keeps one clause per chunk, which makes
    citations exact. Compare later with RecursiveCharacterTextSplitter.
    """
    raise NotImplementedError("TODO(week-1): chunk_document")


def chunk_documents(docs: list[SourceDocument]) -> list[Chunk]:
    return [chunk for doc in docs for chunk in chunk_document(doc)]
