"""Verification layer: deterministic checks on the draft answer.

These run in code, so they hold even if the model ignores its prompt."""

from __future__ import annotations

from src.schemas.answer import Answer
from src.schemas.intake import IntakeResult
from src.schemas.ticket import Ticket


def verify_answer(
    answer: Answer,
    *,
    intake: IntakeResult,
    retrieved_sources: set[tuple[str, str]],
    ticket_from_tool: Ticket | None,
) -> list[str]:
    """Return a list of problems. An empty list means the answer may be sent.

    TODO(week-1): implement these rules, one `if` each:
      1. A policy_question answer with status "ok" must have at least one citation.
      2. Every citation (file, section) must be in `retrieved_sources`
         (the model may not cite a clause retrieval never returned).
      3. If answer.ticket is set, it must equal `ticket_from_tool`
         (the model may not invent or edit a ticket).
      4. A repair_request with urgency "emergency" must have a ticket.
    Then add a test for each rule in tests/test_verification.py.
    """
    raise NotImplementedError("TODO(week-1): verify_answer")


def safe_error(problems: list[str]) -> Answer:
    """What the tenant sees when verification fails. Details go to the trace, not the user."""
    return Answer(
        text="Sorry, I could not produce a reliable answer. A staff member will follow up with you.",
        status="safe_error",
    )
