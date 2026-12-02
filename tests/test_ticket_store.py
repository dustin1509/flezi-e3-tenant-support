from datetime import datetime, timedelta

from src.agents.ticketing_agent.store import TicketStore


def test_create_assigns_next_id_and_sla(tmp_path):
    store = TicketStore(tmp_path / "tickets.json")
    now = datetime(2026, 12, 1, 9, 0)
    first = store.create("A-1203", "emergency", "Bathroom is flooding", now=now)
    second = store.create("A-1203", "low", "Loose cabinet handle", now=now)
    assert (first.id, second.id) == ("T-0001", "T-0002")
    assert first.sla_due == now + timedelta(hours=4)
    assert second.sla_due == now + timedelta(days=7)


def test_unknown_ticket_returns_none(tmp_path):
    store = TicketStore(tmp_path / "tickets.json")
    assert store.get("T-9999") is None
