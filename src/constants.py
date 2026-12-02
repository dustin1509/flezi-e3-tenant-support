import os

PROJECT_NAME = "Tenant Support Assistant"
LOG_LEVEL = "DEBUG" if os.environ.get("DEBUG") == "True" else "INFO"

KNOWLEDGE_AGENT = "knowledge"
TICKETING_AGENT = "ticketing"

# Graph node names (used by the graph, the API and the UI).
NODE_INTAKE = "intake"
NODE_KNOWLEDGE = "knowledge"
NODE_TICKETING = "ticketing"
NODE_COMPOSE = "compose"
NODE_VERIFY = "verify"

# SLA rules: deterministic business rules, kept in code instead of the prompt.
# Hours allowed to resolve a ticket, by urgency.
SLA_HOURS: dict[str, int] = {
    "emergency": 4,
    "high": 24,
    "medium": 72,
    "low": 168,
}

# Shown as starter chips in the UI.
DEMO_QUESTIONS: list[str] = [
    "What is the late fee if I pay rent 7 days late?",
    "The kitchen tap is leaking. Who pays for the repair?",
    "Water is flooding my bathroom right now!",
    "What is the status of ticket T-0001?",
    "Can I keep a cat in my apartment?",
]
