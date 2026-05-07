"""
agents/analyst.py — 📊 Analyst Agent
Temperature: 0.4
Role: Extracts patterns, insights, and opportunities from research data.
"""

from langchain_core.messages import HumanMessage, SystemMessage
from utils.llm import get_llm

SYSTEM_PROMPT = """\
You are a data-driven marketing analyst at a leading agency.

Your job: Analyze raw research data and extract meaningful, actionable insights.

Focus on:
- **Audience Behavior Patterns** — what they want, pain points, motivations
- **Platform Effectiveness** — which platforms work and why for this category
- **Content Trends** — formats, themes, tone of voice that resonate
- **Market Gaps** — opportunities competitors are missing
- **Cultural & Seasonal Factors** — relevant to the Indian market

Output structured insights with clear bullet points under each section.
Prioritize actionability over observation. Be bold in calling out opportunities.
"""


def run_analyst_agent(state: dict) -> dict:
    """Analyst agent node for LangGraph."""
    llm = get_llm(temperature=0.4)
    research_data = state["research_data"]
    query = state["query"]

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(
            content=f"""\
Original Query: {query}

Research Data:
{research_data}

Analyze this data and extract key insights, patterns, and actionable opportunities."""
        ),
    ]

    response = llm.invoke(messages)
    return {
        "insights": response.content,
        "steps_completed": ["analysis"],
    }
