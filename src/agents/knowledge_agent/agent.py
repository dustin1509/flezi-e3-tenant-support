from src.agents.knowledge_agent.prompts import SYSTEM_PROMPT
from src.agents.knowledge_agent.tools import TOOLS
from src.agents.shared.build import build_agent
from src.constants import KNOWLEDGE_AGENT

agent = build_agent(name=KNOWLEDGE_AGENT, tools=TOOLS, system_prompt=SYSTEM_PROMPT)
