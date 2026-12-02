"""Pipeline B (request-time): search the already-built index.

This module never loads, chunks or re-embeds documents."""

from __future__ import annotations

from dataclasses import dataclass

from src.config import get_settings


@dataclass
class RetrievedChunk:
    text: str
    file: str
    section: str
    score: float | None = None


def get_embeddings():
    """Return the embedding model shared by ingestion and retrieval.

    TODO(week-1): return OpenAIEmbeddings(model=settings.embedding_model,
    base_url=settings.openai_base_url, api_key=settings.openai_api_key).
    If the portal has no embedding model, use a local one instead.
    Ingestion and retrieval MUST use the same embedding model.
    """
    raise NotImplementedError("TODO(week-1): get_embeddings")


def search(query: str, k: int | None = None) -> list[RetrievedChunk]:
    """Return the top-k chunks for `query`, each with its file and section.

    TODO(week-1):
      1. Open the Chroma collection at INDEX_DIR with get_embeddings().
      2. similarity_search_with_score(query, k=k or settings.retrieval_top_k)
      3. Map each result to RetrievedChunk(text, file, section, score).
      4. Return [] when nothing is found; never invent a chunk.
    """
    settings = get_settings()
    _ = k or settings.retrieval_top_k
    raise NotImplementedError("TODO(week-1): search")
