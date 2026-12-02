"""A tiny JSON-file ticket store (mock of a real ticketing system).

In week 2 this moves behind an MCP server; the tools keep the same contract."""

from __future__ import annotations

import json
from datetime import datetime, timedelta
from pathlib import Path

from src.paths import TICKETS_FILE
from src.constants import SLA_HOURS
from src.schemas.intake import Urgency
from src.schemas.ticket import Ticket


class TicketStore:
    def __init__(self, path: Path = TICKETS_FILE) -> None:
        self.path = path

    def _load(self) -> list[Ticket]:
        if not self.path.exists():
            return []
        raw = json.loads(self.path.read_text(encoding="utf-8"))
        return [Ticket.model_validate(item) for item in raw]

    def _save(self, tickets: list[Ticket]) -> None:
        data = [t.model_dump(mode="json") for t in tickets]
        self.path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    def get(self, ticket_id: str) -> Ticket | None:
        """Return the ticket, or None. Callers must turn None into NOT_FOUND, never invent one."""
        return next((t for t in self._load() if t.id == ticket_id.upper()), None)

    def create(self, unit_id: str, urgency: Urgency, description: str, now: datetime | None = None) -> Ticket:
        tickets = self._load()
        now = now or datetime.now()
        next_number = max((int(t.id.split("-")[1]) for t in tickets), default=0) + 1
        ticket = Ticket(
            id=f"T-{next_number:04d}",
            unit_id=unit_id,
            urgency=urgency,
            description=description,
            created_at=now,
            sla_due=now + timedelta(hours=SLA_HOURS[urgency]),  # SLA is a code rule, not an LLM guess
        )
        self._save([*tickets, ticket])
        return ticket
