from src.agents.shared.build import build_agent
from src.agents.ticketing_agent.prompts import SYSTEM_PROMPT
from src.agents.ticketing_agent.tools import TOOLS
from src.constants import TICKETING_AGENT

agent = build_agent(name=TICKETING_AGENT, tools=TOOLS, system_prompt=SYSTEM_PROMPT)
