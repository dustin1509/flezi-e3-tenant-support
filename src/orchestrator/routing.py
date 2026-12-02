"""Deterministic routing after intake (Orchestration layer).

Plain Python, no LLM: the classifier already produced typed intents, so
choosing the next nodes is a business rule. Worked example for the
conditional edge in graph.py."""

from __future__ import annotations

from src.constants import NODE_COMPOSE, NODE_KNOWLEDGE, NODE_TICKETING
from src.schemas.intake import IntakeResult


def route_after_intake(intake: IntakeResult) -> list[str]:
    """Return every node that must run next.

    - policy_question               -> knowledge
    - repair_request, ticket_status -> ticketing
    - both kinds in one message     -> knowledge AND ticketing (run in parallel)
    - only "other"                  -> compose (polite out-of-scope reply)
    """
    targets: list[str] = []
    if "policy_question" in intake.intents:
        targets.append(NODE_KNOWLEDGE)
    if {"repair_request", "ticket_status"} & set(intake.intents):
        targets.append(NODE_TICKETING)
    return targets or [NODE_COMPOSE]
