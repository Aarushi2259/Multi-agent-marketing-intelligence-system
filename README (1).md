# 🧠 Multi-Agent Marketing Intelligence System

> **Decision-making AI system** tailored for agencies like **Publicis Groupe India**
> Built with: LangGraph · FastAPI · Streamlit · OpenAI / Grok

---

## 🏗️ Architecture

```
User Query
   ↓
🔍 Research Agent   →  Trends, audience, competitors
   ↓
📊 Analyst Agent    →  Insights, patterns, opportunities
   ↓
🧠 Strategy Agent   →  Actionable marketing plan
   ↓
📝 Report Agent     →  Structured executive report
   ↓
Final Output
```

Each step is a **LangGraph node**. State flows sequentially through the pipeline.

---

## 📁 Project Structure

```
project/
├── app.py                 # FastAPI backend (REST API)
├── streamlit_app.py       # Streamlit UI
├── .env.example           # Copy to .env and add your API key
├── requirements.txt
│
├── agents/
│   ├── research.py        # 🔍 Research Agent
│   ├── analyst.py         # 📊 Analyst Agent
│   ├── strategy.py        # 🧠 Strategy Agent
│   └── report.py          # 📝 Report Agent
│
├── graph/
│   └── workflow.py        # LangGraph pipeline orchestration
│
└── utils/
    └── llm.py             # LLM client (OpenAI or Grok)
```

---

## ⚡ Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Set your API key
```bash
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY (or GROK_API_KEY)
```

### 3. Start the FastAPI backend
```bash
python app.py
# → Running at http://localhost:8000
# → Docs at http://localhost:8000/docs
```

### 4. Start the Streamlit UI (new terminal)
```bash
streamlit run streamlit_app.py
# → Opens at http://localhost:8501
```

---

## 🔌 API Usage

### Analyze endpoint
```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"query": "Marketing strategy for a skincare brand targeting Gen Z in India"}'
```

### Response fields
| Field | Description |
|-------|-------------|
| `research_data` | Raw trends, audience & competitor data |
| `insights` | Extracted patterns and opportunities |
| `strategy` | Actionable marketing recommendations |
| `final_report` | Structured executive report (Markdown) |
| `steps_completed` | List of agents that ran |

---

## 🔄 Switching LLM Provider

In your `.env` file:

```env
# Use OpenAI (default)
LLM_PROVIDER=openai
OPENAI_API_KEY=sk-...

# Use Grok (xAI)
LLM_PROVIDER=grok
GROK_API_KEY=xai-...
```

---

## 🧩 Extending the System

To add a new agent:
1. Create `agents/your_agent.py` with a `run_your_agent(state: dict) -> dict` function
2. Register it as a node in `graph/workflow.py`
3. Add it to the edge chain

---

## 📖 Example Queries

- *"What marketing strategy should I use for a skincare brand targeting Gen Z in India?"*
- *"How should a D2C food startup in Mumbai market their healthy snacks?"*
- *"Digital marketing plan for a luxury fashion brand entering the Indian market"*
- *"Best strategy for a fintech app targeting tier-2 cities in India"*
