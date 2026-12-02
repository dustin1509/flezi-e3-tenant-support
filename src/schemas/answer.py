from pydantic import BaseModel, Field

from src.schemas.ticket import Ticket


class Citation(BaseModel):
    file: str = Field(description="Source document, e.g. lease_contract.md")
    section: str = Field(description="Clause or heading, e.g. 4.3")


class Answer(BaseModel):
    """The final, verified reply returned to the tenant."""

    text: str
    citations: list[Citation] = Field(default_factory=list)
    ticket: Ticket | None = None
    status: str = Field(default="ok", description="ok | insufficient_evidence | safe_error")
