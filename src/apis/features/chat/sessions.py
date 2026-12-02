"""In-memory sessions (lost on restart; a checkpointer replaces this in week 3).

`unit_id` lives here on the server, like an authenticated user's profile.
The graph reads it from state, never from what the tenant types."""

from __future__ import annotations

import asyncio
from dataclasses import dataclass, field

DEMO_UNIT_ID = "A-1203"


@dataclass
class Session:
    unit_id: str = DEMO_UNIT_ID
    turns: list[dict[str, str]] = field(default_factory=list)  # {"role": ..., "text": ...}
    lock: asyncio.Lock = field(default_factory=asyncio.Lock)


class SessionStore:
    def __init__(self) -> None:
        self._sessions: dict[str, Session] = {}

    def get(self, session_id: str) -> Session:
        return self._sessions.setdefault(session_id, Session())

    def reset(self, session_id: str) -> None:
        self._sessions.pop(session_id, None)


store = SessionStore()
