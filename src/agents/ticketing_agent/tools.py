from langchain_core.tools import tool

from src.agents.ticketing_agent.store import TicketStore
from src.schemas.intake import Urgency

store = TicketStore()


@tool
def create_repair_ticket(unit_id: str, urgency: Urgency, description: str) -> str:
    """Open a repair ticket for a tenant's unit.

    Args:
        unit_id: The tenant's unit, e.g. "A-1203". Comes from the trusted session, not from chat text.
        urgency: low | medium | high | emergency
        description: Short description of the problem.

    TODO(week-1):
      1. ticket = store.create(unit_id, urgency, description)
      2. Return a compact, factual string (or JSON) with id, urgency and sla_due.
    """
    raise NotImplementedError("TODO(week-1): create_repair_ticket")


@tool
def get_ticket_status(ticket_id: str) -> str:
    """Look up the status and due date of an existing ticket, e.g. "T-0001".

    TODO(week-1):
      1. ticket = store.get(ticket_id)
      2. If None, return "NOT_FOUND: ticket <id> does not exist" (never a default ticket).
      3. Otherwise return id, status, urgency and sla_due.
    """
    raise NotImplementedError("TODO(week-1): get_ticket_status")


TOOLS = [create_repair_ticket, get_ticket_status]
