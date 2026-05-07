# 🧠 Multi-Agent Marketing Intelligence System

> **AI-powered marketing decision engine** — 4 specialized agents collaborate sequentially to turn a marketing question into an executive-ready report.
>
> Built with: **LangGraph** · **FastAPI** · **Streamlit** · **Groq / OpenAI**

---

## 🏗️ Architecture

```
User Query
   ↓
🔍 Research Agent  (temp 0.5)  →  Trends, audience, competitors
   ↓
📊 Analyst Agent   (temp 0.4)  →  Insights, patterns, opportunities
   ↓
🧠 Strategy Agent  (temp 0.8)  →  Actionable marketing plan
   ↓
📝 Report Agent    (temp 0.3)  →  Structured executive report
   ↓
Final Output (JSON + Markdown)
```

Each step is a **LangGraph node**. A `MarketingState` TypedDict flows through the pipeline — each agent reads what it needs and writes its output back.

---

## 📁 Project Structure

```
├── app.py                 # FastAPI backend (REST API)
├── streamlit_app.py       # Streamlit UI (beautiful frontend)
├── .env                   # Your API keys (git-ignored)
├── .env.example           # Template for .env
├── requirements.txt       # Python dependencies
│
├── agents/
│   ├── research.py        # 🔍 Research Agent  — gathers data
│   ├── analyst.py         # 📊 Analyst Agent   — extracts patterns
│   ├── strategy.py        # 🧠 Strategy Agent  — builds plan
│   └── report.py          # 📝 Report Agent    — compiles report
│
├── graph/
│   └── workflow.py        # LangGraph pipeline orchestration
│
└── utils/
    └── llm.py             # LLM provider switch (Groq / OpenAI)
```

---

## ⚡ Quick Start

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure your API key

```bash
cp .env.example .env
# Edit .env → add your GROQ_API_KEY (or OPENAI_API_KEY)
```

### 3. Start the FastAPI backend

```bash
python app.py
# → Running at http://localhost:8000
# → Swagger docs at http://localhost:8000/docs
```

### 4. Start the Streamlit UI *(new terminal)*

```bash
streamlit run streamlit_app.py
# → Opens at http://localhost:8501
```

---

## 🔌 API Endpoints

### `POST /analyze`

Run the full 4-agent pipeline.

```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"query": "Marketing strategy for a skincare brand targeting Gen Z in India"}'
```

**Response fields:**

| Field | Description |
|-------|-------------|
| `research_data` | Raw trends, audience & competitor data |
| `insights` | Extracted patterns and opportunities |
| `strategy` | Actionable marketing recommendations |
| `final_report` | Structured executive report (Markdown) |
| `steps_completed` | List of agents that ran |

### `GET /agents`

Returns info about all 4 agents (name, role, temperature, output key).

### `GET /`

Health check — returns status and current LLM provider.

---

## 🔄 Switching LLM Provider

One env var swaps the entire backend:

```env
# Use Groq (default — fast, free tier available)
LLM_PROVIDER=groq
GROQ_API_KEY=gsk_...
GROQ_MODEL=llama-3.3-70b-versatile

# Use OpenAI
LLM_PROVIDER=openai
OPENAI_API_KEY=sk-...
OPENAI_MODEL=gpt-4o-mini
```

---

## 🧩 Extending the System

To add a new agent:

1. Create `agents/your_agent.py` with a `run_your_agent(state: dict) -> dict` function
2. Return a **partial state dict** (only the keys you're updating)
3. Register it as a node in `graph/workflow.py`
4. Add it to the edge chain

---

## 📖 Example Queries

- *"What marketing strategy should I use for a skincare brand targeting Gen Z in India?"*
- *"How should a D2C food startup in Mumbai market their healthy snacks?"*
- *"Digital marketing plan for a luxury fashion brand entering the Indian market"*
- *"Best strategy for a fintech app targeting tier-2 cities in India"*
- *"Content strategy for an EdTech platform targeting working professionals"*
