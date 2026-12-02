from collections.abc import Sequence

from langchain.agents import create_agent
from langchain.agents.middleware import AgentMiddleware, ToolRetryMiddleware
from langchain_core.tools import BaseTool

from src.llm import llm


def build_agent(
    *,
    name: str,
    tools: Sequence[BaseTool],
    system_prompt: str | None,
    middleware: Sequence[AgentMiddleware] = (),
    state_schema=None,
    response_format=None,
):
    """Every domain agent is built through this one function, with the same
    model and the same fault-tolerance middleware. Only name, tools, prompt
    and (optionally) a structured response format differ per agent.

    Note: ToolRetryMiddleware is safe for read-only tools. Tools with side
    effects (creating a ticket) must be idempotent before they are retried."""
    return create_agent(
        model=llm,
        tools=tools,
        system_prompt=system_prompt,
        middleware=[*middleware, ToolRetryMiddleware(max_retries=2)],
        state_schema=state_schema,
        response_format=response_format,
        name=name,
    )
