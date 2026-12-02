from datetime import datetime

import pytest
from pydantic import ValidationError

from src.schemas.answer import Answer, Citation
from src.schemas.intake import IntakeResult
from src.schemas.ticket import Ticket


def test_intake_needs_at_least_one_intent():
    with pytest.raises(ValidationError):
        IntakeResult(intents=[])


def test_intake_rejects_unknown_intent():
    with pytest.raises(ValidationError):
        IntakeResult(intents=["refund"])


def test_ticket_id_format_is_enforced():
    now = datetime(2026, 12, 1, 9, 0)
    with pytest.raises(ValidationError):
        Ticket(id="TCK-1", unit_id="A-1203", urgency="low", description="loose handle", created_at=now, sla_due=now)


def test_answer_defaults():
    answer = Answer(text="ok", citations=[Citation(file="lease_contract.md", section="4.3")])
    assert answer.status == "ok" and answer.ticket is None
