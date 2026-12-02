"""The graph's shared state: the contract every node reads from and writes to.

Each node returns ONLY the keys it owns. `knowledge` and `ticketing` can run
in the same superstep, so they write different keys and never overwrite
each other."""

from typing import TypedDict

from src.schemas.answer import Answer, Citation
from src.schemas.intake import IntakeResult
from src.schemas.ticket import Ticket


class TenantState(TypedDict, total=False):
    # Set by the API from the trusted session, never from chat text.
    request_id: str
    unit_id: str
    message: str

    # intake node
    intake: IntakeResult

    # knowledge node
    knowledge_text: str | None
    citations: list[Citation]
    retrieved_sources: list[tuple[str, str]]  # (file, section) actually returned by retrieval

    # ticketing node
    ticket: Ticket | None
    ticket_text: str | None

    # compose -> verify
    draft: Answer
    answer: Answer
