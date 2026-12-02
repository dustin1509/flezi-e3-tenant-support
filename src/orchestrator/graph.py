"""The week-1 LangGraph workflow (Orchestration layer).

    START -> intake -> (knowledge | ticketing | both | compose) -> compose -> verify -> END

Run `build_graph()` once and reuse the compiled graph."""

from __future__ import annotations

from langgraph.graph import END, START, StateGraph

from src.constants import NODE_COMPOSE, NODE_INTAKE, NODE_KNOWLEDGE, NODE_TICKETING, NODE_VERIFY
from src.orchestrator.intake import classify_intake
from src.orchestrator.routing import route_after_intake
from src.orchestrator.state import TenantState
from src.schemas.answer import Answer
from src.verification.checks import safe_error, verify_answer


async def intake_node(state: TenantState) -> dict:
    return {"intake": await classify_intake(state["message"])}


def route(state: TenantState) -> list[str]:
    return route_after_intake(state["intake"])


async def knowledge_node(state: TenantState) -> dict:
    """TODO(week-1):
      1. Run the knowledge agent on state["message"]
         (from src.agents.knowledge_agent.agent import agent; await agent.ainvoke(...)).
      2. Return knowledge_text, citations and retrieved_sources.
         Tip: call src.retrieval.retriever.search() here too, or use the agent's
         response_format, so citations come from real retrieved chunks.
    """
    raise NotImplementedError("TODO(week-1): knowledge_node")


async def ticketing_node(state: TenantState) -> dict:
    """TODO(week-1):
      - repair_request: create a ticket for state["unit_id"] with intake.urgency
        and intake.issue_summary (call the store/tool directly, or via the agent).
      - ticket_status: look up intake.ticket_id; NOT_FOUND must stay NOT_FOUND.
      Return ticket and ticket_text.
    """
    raise NotImplementedError("TODO(week-1): ticketing_node")


def compose_node(state: TenantState) -> dict:
    """Merge whatever the specialist nodes produced into one draft answer."""
    parts = [text for text in (state.get("knowledge_text"), state.get("ticket_text")) if text]
    if not parts:
        text = "Sorry, I can only help with your lease, fees, building rules and repair tickets."
        return {"draft": Answer(text=text, status="ok")}
    return {
        "draft": Answer(
            text="\n\n".join(parts),
            citations=state.get("citations", []),
            ticket=state.get("ticket"),
        )
    }


def verify_node(state: TenantState) -> dict:
    """Code checks, not prompt instructions: a failed check returns a safe error."""
    draft = state["draft"]
    problems = verify_answer(
        draft,
        intake=state["intake"],
        retrieved_sources=set(state.get("retrieved_sources", [])),
        ticket_from_tool=state.get("ticket"),
    )
    return {"answer": safe_error(problems) if problems else draft}


def build_graph():
    graph = StateGraph(TenantState)
    graph.add_node(NODE_INTAKE, intake_node)
    graph.add_node(NODE_KNOWLEDGE, knowledge_node)
    graph.add_node(NODE_TICKETING, ticketing_node)
    graph.add_node(NODE_COMPOSE, compose_node)
    graph.add_node(NODE_VERIFY, verify_node)

    graph.add_edge(START, NODE_INTAKE)
    # The routing function may return several nodes; they run in the same superstep.
    graph.add_conditional_edges(NODE_INTAKE, route, [NODE_KNOWLEDGE, NODE_TICKETING, NODE_COMPOSE])
    # Both specialists converge on compose, which runs once after them.
    graph.add_edge(NODE_KNOWLEDGE, NODE_COMPOSE)
    graph.add_edge(NODE_TICKETING, NODE_COMPOSE)
    graph.add_edge(NODE_COMPOSE, NODE_VERIFY)
    graph.add_edge(NODE_VERIFY, END)
    return graph.compile()
