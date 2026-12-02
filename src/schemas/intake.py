"""What the Intake step extracts from a tenant message.

This is the contract between the LLM classifier and the rest of the graph:
the routing code only ever reads these typed fields, never free text."""

from typing import Literal

from pydantic import BaseModel, Field

Intent = Literal["policy_question", "repair_request", "ticket_status", "other"]
Urgency = Literal["low", "medium", "high", "emergency"]


class IntakeResult(BaseModel):
    intents: list[Intent] = Field(min_length=1, description="Every intent in the message; can be more than one.")
    urgency: Urgency = Field(default="low", description="Only meaningful for repair requests.")
    issue_summary: str | None = Field(default=None, description="Short description of the problem, if any.")
    ticket_id: str | None = Field(default=None, description="Ticket id mentioned by the tenant, e.g. T-0001.")
