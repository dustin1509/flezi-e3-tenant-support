"""Intake step: turn a free-text tenant message into a typed IntakeResult."""

from __future__ import annotations

from src.schemas.intake import IntakeResult

INTAKE_PROMPT = """You classify messages sent to a residential building's tenant support desk.
Return every intent present in the message:
- policy_question: lease terms, fees, payments, building rules
- repair_request: something in the unit is broken or not working
- ticket_status: asking about an existing ticket (e.g. T-0001)
- other: anything else
For repair requests set urgency:
- emergency: flooding, fire, gas smell, no power, safety risk
- high: no hot water, broken lock, appliance making the unit hard to use
- medium: leaking tap, broken AC in one room
- low: cosmetic issues"""


async def classify_intake(message: str) -> IntakeResult:
    """Classify one message with structured output.

    TODO(week-1):
      1. from src.llm import llm
      2. result = await llm.with_structured_output(IntakeResult).ainvoke(
             [SystemMessage(INTAKE_PROMPT), HumanMessage(message)])
      3. Add a fallback: if the call fails or returns invalid output,
         return IntakeResult(intents=["other"]) instead of crashing.
      4. Safety net in code: if the message mentions "flood", "fire" or "gas",
         force urgency="emergency" even if the model said otherwise.
    """
    raise NotImplementedError("TODO(week-1): classify_intake")
