"""Pipeline A (document-time): load → chunk → embed → write the index.

Run it whenever data/raw/ changes:

    python -m src.ingestion.build_index

It produces no user answer. The chat API only reads the finished index."""

from __future__ import annotations

from src.paths import INDEX_DIR, MANIFEST_FILE
from src.ingestion.chunker import chunk_documents
from src.ingestion.loaders import load_documents
from src.logging import get_logger

logger = get_logger("Ingestion")


def build_index() -> int:
    """Build the vector index and the ingestion manifest. Returns the chunk count.

    TODO(week-1):
      1. docs = load_documents(); chunks = chunk_documents(docs)
      2. Create the embedding model (see src/retrieval/retriever.py: get_embeddings()).
      3. Write the chunks into a Chroma collection persisted at INDEX_DIR
         (langchain_chroma.Chroma.from_texts(texts, embeddings, metadatas=..., persist_directory=...)).
      4. Write MANIFEST_FILE (CSV: file, chunks, built_at) so you can prove what was indexed.
      5. Validate before finishing: every chunk has "file" and "section" metadata.
    """
    docs = load_documents()
    logger.info("Loaded %d documents", len(docs))
    chunks = chunk_documents(docs)
    raise NotImplementedError(
        f"TODO(week-1): embed {len(chunks)} chunks into {INDEX_DIR} and write {MANIFEST_FILE}"
    )


if __name__ == "__main__":
    count = build_index()
    logger.info("Indexed %d chunks", count)
