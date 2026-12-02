from src.constants import NODE_COMPOSE, NODE_KNOWLEDGE, NODE_TICKETING
from src.orchestrator.routing import route_after_intake
from src.schemas.intake import IntakeResult


def test_policy_goes_to_knowledge():
    assert route_after_intake(IntakeResult(intents=["policy_question"])) == [NODE_KNOWLEDGE]


def test_repair_and_status_go_to_ticketing():
    assert route_after_intake(IntakeResult(intents=["repair_request"])) == [NODE_TICKETING]
    assert route_after_intake(IntakeResult(intents=["ticket_status"])) == [NODE_TICKETING]


def test_mixed_message_runs_both_in_parallel():
    intake = IntakeResult(intents=["repair_request", "policy_question"])
    assert route_after_intake(intake) == [NODE_KNOWLEDGE, NODE_TICKETING]


def test_out_of_scope_goes_straight_to_compose():
    assert route_after_intake(IntakeResult(intents=["other"])) == [NODE_COMPOSE]
