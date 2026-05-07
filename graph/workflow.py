"""
graph/workflow.py — The Brain

A MarketingState TypedDict flows through 4 LangGraph nodes sequentially.
Each agent reads from state and writes its output back — clean, composable,
easy to extend.

Pipeline: Research → Analyst → Strategy → Report
"""

import operator
from typing import Annotated, List
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, END

from agents.research import run_research_agent
from agents.analyst import run_analyst_agent
from agents.strategy import run_strategy_agent
from agents.report import run_report_agent


# ── State Schema ──────────────────────────────────────────────────────────────

class MarketingState(TypedDict, total=False):
    """State that flows through the entire pipeline."""

    query: str                                                      # User's original question
    research_data: str                                              # Output from Research Agent
    insights: str                                                   # Output from Analyst Agent
    strategy: str                                                   # Output from Strategy Agent
    final_report: str                                               # Output from Report Agent
    steps_completed: Annotated[List[str], operator.add]             # Tracks pipeline progress (auto-merged)
    error: str                                                      # Error message if any step fails


# ── Safe Wrappers ─────────────────────────────────────────────────────────────
# Wrap each agent so a single failure doesn't crash the whole pipeline.

def _safe_research(state: dict) -> dict:
    try:
        return run_research_agent(state)
    except Exception as e:
        return {
            "research_data": f"[Research Agent Error] {e}",
            "steps_completed": ["research (failed)"],
        }


def _safe_analyst(state: dict) -> dict:
    try:
        return run_analyst_agent(state)
    except Exception as e:
        return {
            "insights": f"[Analyst Agent Error] {e}",
            "steps_completed": ["analysis (failed)"],
        }


def _safe_strategy(state: dict) -> dict:
    try:
        return run_strategy_agent(state)
    except Exception as e:
        return {
            "strategy": f"[Strategy Agent Error] {e}",
            "steps_completed": ["strategy (failed)"],
        }


def _safe_report(state: dict) -> dict:
    try:
        return run_report_agent(state)
    except Exception as e:
        return {
            "final_report": f"[Report Agent Error] {e}",
            "steps_completed": ["report (failed)"],
        }


# ── Graph Builder ─────────────────────────────────────────────────────────────

def build_graph():
    """Build and compile the LangGraph multi-agent pipeline."""

    graph = StateGraph(MarketingState)

    # Register agent nodes (with error handling)
    graph.add_node("research", _safe_research)
    graph.add_node("analyst", _safe_analyst)
    graph.add_node("strategy", _safe_strategy)
    graph.add_node("report", _safe_report)

    # Define sequential edges
    graph.set_entry_point("research")
    graph.add_edge("research", "analyst")
    graph.add_edge("analyst", "strategy")
    graph.add_edge("strategy", "report")
    graph.add_edge("report", END)

    return graph.compile()


# ── Public Interface ──────────────────────────────────────────────────────────

# Compile once at import time for reuse
_compiled_graph = None


def _get_graph():
    global _compiled_graph
    if _compiled_graph is None:
        _compiled_graph = build_graph()
    return _compiled_graph


def run_marketing_pipeline(query: str) -> dict:
    """
    Run the full marketing intelligence pipeline.

    Args:
        query: The marketing question from the user.

    Returns:
        Final state dict with all agent outputs.
    """
    app = _get_graph()
    initial_state: MarketingState = {
        "query": query,
        "steps_completed": [],
    }

    final_state = app.invoke(initial_state)
    return dict(final_state)
