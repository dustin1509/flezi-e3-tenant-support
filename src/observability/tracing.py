"""Operations layer: tracing config for every graph run.

LangSmith tracing turns on from the environment (LANGSMITH_TRACING=true,
LANGSMITH_API_KEY, LANGSMITH_PROJECT). This module only adds a stable
run name, tags and a request id so one request is easy to find."""

from __future__ import annotations

import uuid
from typing import Any


def new_request_id() -> str:
    return uuid.uuid4().hex[:12]


def run_config(*, request_id: str, session_id: str) -> dict[str, Any]:
    """Config passed to graph.ainvoke / graph.astream.

    Never put secrets, full documents or personal data in metadata."""
    return {
        "run_name": "tenant-support-turn",
        "tags": ["week-1", "tenant-support"],
        "metadata": {"request_id": request_id, "session_id": session_id},
    }
