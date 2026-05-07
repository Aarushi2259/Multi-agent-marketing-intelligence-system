"""
app.py — FastAPI Backend

POST /analyze  — runs the full pipeline, returns all agent outputs as JSON
GET  /agents   — lists all agents and their roles
Auto-docs at http://localhost:8000/docs
"""

import os
import sys
import traceback

# Ensure project root is on the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List

from graph.workflow import run_marketing_pipeline


# ── App ───────────────────────────────────────────────────────────────────────

app = FastAPI(
    title="Marketing Intelligence API",
    description=(
        "Multi-Agent AI system for marketing strategy — "
        "powered by LangGraph. Runs 4 agents sequentially: "
        "Research → Analyst → Strategy → Report."
    ),
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# ── Request / Response Models ─────────────────────────────────────────────────

class QueryRequest(BaseModel):
    query: str = Field(..., min_length=3, description="The marketing query to analyze")


class AgentInfo(BaseModel):
    name: str
    emoji: str
    role: str
    temperature: float
    output_key: str


class AgentsResponse(BaseModel):
    agents: List[AgentInfo]
    pipeline: str


class PipelineResponse(BaseModel):
    query: str
    research_data: str
    insights: str
    strategy: str
    final_report: str
    steps_completed: List[str]


# ── Routes ────────────────────────────────────────────────────────────────────

@app.get("/")
def health_check():
    """Health check endpoint."""
    return {
        "status": "ok",
        "service": "Marketing Intelligence API",
        "version": "1.0.0",
        "provider": os.getenv("LLM_PROVIDER", "groq"),
    }


@app.post("/analyze", response_model=PipelineResponse)
def analyze(request: QueryRequest):
    """
    Run the full 4-agent marketing intelligence pipeline.

    Flow: Research → Analyst → Strategy → Report
    """
    try:
        result = run_marketing_pipeline(request.query)
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(
            status_code=500,
            detail=f"Pipeline error: {type(e).__name__}: {str(e)}",
        )

    return PipelineResponse(
        query=result.get("query", request.query),
        research_data=result.get("research_data", ""),
        insights=result.get("insights", ""),
        strategy=result.get("strategy", ""),
        final_report=result.get("final_report", ""),
        steps_completed=result.get("steps_completed", []),
    )


@app.get("/agents", response_model=AgentsResponse)
def list_agents():
    """Returns info about the 4 agents in the pipeline."""
    return AgentsResponse(
        pipeline="Research → Analyst → Strategy → Report",
        agents=[
            AgentInfo(
                name="Research Agent",
                emoji="🔍",
                role="Gathers trends, audience data, competitor intelligence",
                temperature=0.5,
                output_key="research_data",
            ),
            AgentInfo(
                name="Analyst Agent",
                emoji="📊",
                role="Extracts patterns, insights & opportunities",
                temperature=0.4,
                output_key="insights",
            ),
            AgentInfo(
                name="Strategy Agent",
                emoji="🧠",
                role="Builds actionable marketing plan",
                temperature=0.8,
                output_key="strategy",
            ),
            AgentInfo(
                name="Report Agent",
                emoji="📝",
                role="Compiles executive report in structured format",
                temperature=0.3,
                output_key="final_report",
            ),
        ],
    )


# ── Run ───────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
    )
