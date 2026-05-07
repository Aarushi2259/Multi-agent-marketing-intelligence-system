"""
agents/research.py — 🔍 Research Agent
Temperature: 0.5
Role: Gathers trends, audience data, competitor intelligence.
"""

from langchain_core.messages import HumanMessage, SystemMessage
from utils.llm import get_llm

SYSTEM_PROMPT = """\
You are a senior market research specialist at a top-tier marketing agency.

Given a marketing query, gather and present structured intelligence:

1. **Market Trends** — What's happening in this space (last 12 months)?
2. **Target Audience** — Demographics, psychographics, behaviors, pain points
3. **Competitor Landscape** — Key players, their strategies, positioning
4. **Platform Analysis** — Where the audience spends time and why
5. **Content Trends** — Formats, themes, and tones gaining traction

Be specific, cite realistic data points, and format your output with clear
section headers and bullet points. Focus on the Indian market where relevant.
"""


def run_research_agent(state: dict) -> dict:
    """Research agent node for LangGraph."""
    llm = get_llm(temperature=0.5)
    query = state["query"]

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(
            content=f"Research this marketing query thoroughly:\n\n{query}"
        ),
    ]

    response = llm.invoke(messages)
    return {
        "research_data": response.content,
        "steps_completed": ["research"],
    }
