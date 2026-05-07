"""
agents/strategy.py — 🧠 Strategy Agent
Temperature: 0.8
Role: Builds actionable, creative marketing plans from analyst insights.
"""

from langchain_core.messages import HumanMessage, SystemMessage
from utils.llm import get_llm

SYSTEM_PROMPT = """\
You are a senior marketing strategist with 15+ years of experience.

Your job: Turn analyst insights into a concrete, actionable marketing strategy.

Your strategy MUST include:
1. **Target Audience Definition** — demographics, psychographics, behavioral segments
2. **Platform Strategy** — which platforms to use and WHY (with priority ranking)
3. **Content Ideas** — 5 specific campaign or content ideas with brief descriptions
4. **Messaging & Tone** — how the brand should communicate
5. **Budget Allocation** — rough % split across channels
6. **KPIs** — metrics to track and target values

Make recommendations specific to the Indian market context.
Be bold, creative, and data-backed. Avoid generic advice.
"""


def run_strategy_agent(state: dict) -> dict:
    """Strategy agent node for LangGraph."""
    llm = get_llm(temperature=0.8)
    insights = state["insights"]
    query = state["query"]

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(
            content=f"""\
Original Query: {query}

Analyst Insights:
{insights}

Based on these insights, create a comprehensive, actionable marketing strategy."""
        ),
    ]

    response = llm.invoke(messages)
    return {
        "strategy": response.content,
        "steps_completed": ["strategy"],
    }
