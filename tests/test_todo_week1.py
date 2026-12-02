"""Specs for the week-1 TODOs. Remove the `skip` marker on a test once you
implement the matching function, and make it pass."""

from datetime import datetime

import pytest

from src.ingestion.loaders import SourceDocument
from src.schemas.answer import Answer, Citation
from src.schemas.intake import IntakeResult
from src.schemas.ticket import Ticket

TODO = pytest.mark.skip(reason="TODO(week-1): implement, then remove this marker")


@TODO
def test_chunker_keeps_file_and_section():
    from src.ingestion.chunker import chunk_document

    doc = SourceDocument(file="lease_contract.md", text="# Lease\n\n## 4.1 Grace period\nOn time by the 5th.\n\n## 4.3 Late payment\n2% fee.")
    chunks = chunk_document(doc)
    assert [c.metadata["section"] for c in chunks] == ["4.1", "4.3"]
    assert all(c.metadata["file"] == "lease_contract.md" for c in chunks)


@TODO
def test_policy_answer_without_citation_is_rejected():
    from src.verification.checks import verify_answer

    problems = verify_answer(
        Answer(text="The fee is 2%."),
        intake=IntakeResult(intents=["policy_question"]),
        retrieved_sources=set(),
        ticket_from_tool=None,
    )
    assert problems


@TODO
def test_citation_must_come_from_retrieval():
    from src.verification.checks import verify_answer

    answer = Answer(text="The fee is 2%.", citations=[Citation(file="lease_contract.md", section="9.9")])
    problems = verify_answer(
        answer,
        intake=IntakeResult(intents=["policy_question"]),
        retrieved_sources={("lease_contract.md", "4.3")},
        ticket_from_tool=None,
    )
    assert problems


@TODO
def test_invented_ticket_is_rejected():
    from src.verification.checks import verify_answer

    now = datetime(2026, 12, 1, 9, 0)
    fake = Ticket(id="T-0099", unit_id="A-1203", urgency="low", description="handle", created_at=now, sla_due=now)
    problems = verify_answer(
        Answer(text="Created T-0099", ticket=fake),
        intake=IntakeResult(intents=["repair_request"]),
        retrieved_sources=set(),
        ticket_from_tool=None,
    )
    assert problems


@TODO
def test_unknown_ticket_status_is_not_found():
    from src.agents.ticketing_agent.tools import get_ticket_status

    assert get_ticket_status.invoke({"ticket_id": "T-9999"}).startswith("NOT_FOUND")
