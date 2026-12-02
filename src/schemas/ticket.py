from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field

from src.schemas.intake import Urgency

TicketStatus = Literal["open", "in_progress", "resolved"]


class Ticket(BaseModel):
    id: str = Field(pattern=r"^T-\d{4}$")
    unit_id: str
    category: Literal["repair"] = "repair"
    urgency: Urgency
    description: str = Field(min_length=3)
    status: TicketStatus = "open"
    created_at: datetime
    sla_due: datetime
