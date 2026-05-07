"""
streamlit_app.py — Streamlit Frontend

Beautiful UI for the Multi-Agent Marketing Intelligence System.

Features:
  - Live agent status cards in sidebar that animate as pipeline runs
  - 4 tabs: Final Report · Research · Insights · Strategy
  - Example query buttons
  - Markdown download button
"""

import streamlit as st
import httpx
import time

# ── Page Config ───────────────────────────────────────────────────────────────

st.set_page_config(
    page_title="Marketing Intelligence System",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* ── Header ─────────────────────────────────────────── */
    .main-header {
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
        padding: 2.5rem 2rem;
        border-radius: 16px;
        margin-bottom: 2rem;
        text-align: center;
        border: 1px solid rgba(124, 111, 224, 0.2);
        position: relative;
        overflow: hidden;
    }
    .main-header::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(
            ellipse at center,
            rgba(124, 111, 224, 0.08) 0%,
            transparent 70%
        );
        animation: pulse 4s ease-in-out infinite;
    }
    @keyframes pulse {
        0%, 100% { transform: scale(1); opacity: 0.5; }
        50% { transform: scale(1.1); opacity: 1; }
    }
    .main-header h1 {
        color: #ffffff;
        font-size: 2.4rem;
        font-weight: 800;
        margin: 0;
        position: relative;
        letter-spacing: -0.02em;
    }
    .main-header p {
        color: #a0a8d4;
        margin: 0.6rem 0 0;
        font-size: 1rem;
        position: relative;
        font-weight: 400;
    }

    /* ── Agent Cards ────────────────────────────────────── */
    .agent-card {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
        border: 1px solid #2a2a4a;
        border-radius: 12px;
        padding: 1rem 1.2rem;
        margin-bottom: 0.7rem;
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
    }
    .agent-card:hover {
        border-color: #404070;
        transform: translateX(4px);
    }
    .agent-card.active {
        border-color: #7c6fe0;
        box-shadow: 0 0 20px rgba(124, 111, 224, 0.25),
                    inset 0 0 20px rgba(124, 111, 224, 0.05);
        animation: glow 2s ease-in-out infinite;
    }
    @keyframes glow {
        0%, 100% { box-shadow: 0 0 15px rgba(124, 111, 224, 0.2); }
        50% { box-shadow: 0 0 25px rgba(124, 111, 224, 0.4); }
    }
    .agent-card.done {
        border-color: #4caf82;
        background: linear-gradient(135deg, #1a2e1a 0%, #162e21 100%);
    }
    .agent-card h4 {
        color: #e8e8ff;
        margin: 0 0 0.25rem;
        font-size: 0.92rem;
        font-weight: 600;
    }
    .agent-card p {
        color: #7a7a9e;
        margin: 0;
        font-size: 0.78rem;
        font-weight: 400;
    }
    .agent-card .temp-badge {
        display: inline-block;
        background: rgba(124, 111, 224, 0.15);
        color: #9b8ff0;
        padding: 0.15rem 0.5rem;
        border-radius: 20px;
        font-size: 0.65rem;
        font-weight: 600;
        margin-top: 0.4rem;
    }

    /* ── Report Container ───────────────────────────────── */
    .report-container {
        background: linear-gradient(180deg, #0d0d1a 0%, #111122 100%);
        border: 1px solid #2a2a3e;
        border-radius: 14px;
        padding: 2rem 2.5rem;
    }

    /* ── Buttons ────────────────────────────────────────── */
    .stButton > button {
        background: linear-gradient(135deg, #7c6fe0 0%, #5b4fcf 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.75rem 2rem;
        font-size: 1rem;
        font-weight: 600;
        width: 100%;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        letter-spacing: 0.01em;
    }
    .stButton > button:hover {
        opacity: 0.92;
        transform: translateY(-1px);
        box-shadow: 0 6px 20px rgba(124, 111, 224, 0.3);
    }

    /* ── Sidebar ────────────────────────────────────────── */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0a0a14 0%, #0d0d1a 100%);
    }

    /* ── Example Query Buttons ──────────────────────────── */
    .example-btn {
        background: rgba(124, 111, 224, 0.08);
        border: 1px solid rgba(124, 111, 224, 0.2);
        border-radius: 8px;
        padding: 0.6rem 0.9rem;
        color: #b0b0d0;
        font-size: 0.78rem;
        cursor: pointer;
        transition: all 0.2s;
        margin-bottom: 0.4rem;
        display: block;
        width: 100%;
        text-align: left;
    }
    .example-btn:hover {
        background: rgba(124, 111, 224, 0.15);
        border-color: rgba(124, 111, 224, 0.4);
        color: #d0d0ff;
    }

    /* ── Progress Steps ─────────────────────────────────── */
    .step-indicator {
        display: flex;
        justify-content: center;
        gap: 0.5rem;
        margin: 1.5rem 0;
        flex-wrap: wrap;
    }
    .step-dot {
        width: 12px;
        height: 12px;
        border-radius: 50%;
        background: #2a2a4a;
        transition: all 0.3s;
    }
    .step-dot.active {
        background: #7c6fe0;
        box-shadow: 0 0 8px rgba(124, 111, 224, 0.5);
    }
    .step-dot.done {
        background: #4caf82;
    }

    /* ── Tab styling ────────────────────────────────────── */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px;
        padding: 8px 20px;
    }

    /* ── Metrics ────────────────────────────────────────── */
    [data-testid="stMetricValue"] {
        font-size: 1.4rem;
        font-weight: 700;
    }
</style>
""", unsafe_allow_html=True)

# ── Constants ─────────────────────────────────────────────────────────────────

API_URL = "http://localhost:8000"

AGENTS = [
    ("🔍", "Research Agent",  "Trends, audience & competitor data",    "0.5"),
    ("📊", "Analyst Agent",   "Insights, patterns & opportunities",    "0.4"),
    ("🧠", "Strategy Agent",  "Actionable marketing recommendations",  "0.8"),
    ("📝", "Report Agent",    "Structured executive report",           "0.3"),
]

EXAMPLE_QUERIES = [
    "What marketing strategy should I use for a skincare brand targeting Gen Z in India?",
    "How should a D2C food startup in Mumbai market their healthy snacks?",
    "Digital marketing plan for a luxury fashion brand entering the Indian market",
    "Best strategy for a fintech app targeting tier-2 cities in India",
    "Content strategy for an EdTech platform targeting working professionals",
]

# ── Sidebar ───────────────────────────────────────────────────────────────────

with st.sidebar:
    st.markdown("### ⚙️ Configuration")
    api_url = st.text_input("API Endpoint", value=API_URL, help="URL of the FastAPI backend")
    llm_info = st.empty()

    # Try to fetch API health
    try:
        with httpx.Client(timeout=3) as c:
            health = c.get(f"{api_url}/").json()
            provider = health.get("provider", "unknown").upper()
            llm_info.success(f"✅ Connected — Provider: **{provider}**")
    except Exception:
        llm_info.warning("⚠️ API not running")

    st.markdown("---")
    st.markdown("### 🤖 Agent Pipeline")

    # Agent cards (will be updated dynamically during run)
    agent_placeholders = []
    for emoji, name, desc, temp in AGENTS:
        ph = st.empty()
        ph.markdown(f"""
        <div class="agent-card">
            <h4>{emoji} {name}</h4>
            <p>{desc}</p>
            <span class="temp-badge">temp: {temp}</span>
        </div>
        """, unsafe_allow_html=True)
        agent_placeholders.append(ph)

    st.markdown("---")
    st.markdown("### 📌 Try an Example")
    for q in EXAMPLE_QUERIES:
        if st.button(q[:60] + "…" if len(q) > 60 else q, key=f"ex_{hash(q)}"):
            st.session_state["prefill"] = q

# ── Main Header ───────────────────────────────────────────────────────────────

st.markdown("""
<div class="main-header">
    <h1>🧠 Marketing Intelligence System</h1>
    <p>Multi-Agent AI · Research → Insights → Strategy → Report · Powered by LangGraph</p>
</div>
""", unsafe_allow_html=True)

# ── Query Input ───────────────────────────────────────────────────────────────

prefill = st.session_state.pop("prefill", "")
query = st.text_area(
    "💬 What marketing challenge can we solve today?",
    value=prefill,
    placeholder="e.g. What marketing strategy should I use for a skincare brand targeting Gen Z in India?",
    height=110,
)

col1, col2, col3 = st.columns([2, 1, 2])
with col2:
    run_btn = st.button("🚀 Run Analysis", use_container_width=True)


# ── Helper: Update Agent Card ─────────────────────────────────────────────────

def update_agent_card(index: int, status: str):
    """Update an agent card's visual state: '' (idle), 'active', or 'done'."""
    emoji, name, desc, temp = AGENTS[index]
    css_class = {"active": "active", "done": "done"}.get(status, "")

    if status == "active":
        icon = "⏳"
    elif status == "done":
        icon = "✅"
    else:
        icon = emoji

    agent_placeholders[index].markdown(f"""
    <div class="agent-card {css_class}">
        <h4>{icon} {name}</h4>
        <p>{desc}</p>
        <span class="temp-badge">temp: {temp}</span>
    </div>
    """, unsafe_allow_html=True)


# ── Pipeline Execution ────────────────────────────────────────────────────────

if run_btn and query.strip():
    st.markdown("---")

    # Status area
    status_text = st.empty()
    progress_bar = st.progress(0)

    # Tabs for results
    tab_report, tab_research, tab_insights, tab_strategy = st.tabs([
        "📄 Final Report", "🔍 Research", "📊 Insights", "🧠 Strategy"
    ])

    agent_steps = [
        ("🔍 Research Agent is gathering market data…", 0),
        ("📊 Analyst Agent is extracting insights…", 1),
        ("🧠 Strategy Agent is building the plan…", 2),
        ("📝 Report Agent is compiling the report…", 3),
    ]

    try:
        status_text.info("🚀 Starting the 4-agent pipeline…")

        # Animate the first agent as active
        update_agent_card(0, "active")
        progress_bar.progress(5)

        start_time = time.time()

        with httpx.Client(timeout=600) as client:
            # Start a simulated animation in the background
            # Since the API call is blocking, we animate before/after
            for i, (msg, idx) in enumerate(agent_steps):
                update_agent_card(idx, "active")
                if i > 0:
                    update_agent_card(idx - 1, "done")
                status_text.info(msg)
                progress_bar.progress(int((i + 1) / 5 * 100))
                if i < 3:
                    time.sleep(0.5)  # Brief visual pause

            # Actual API call
            response = client.post(
                f"{api_url}/analyze",
                json={"query": query}
            )
            response.raise_for_status()
            data = response.json()

        elapsed = time.time() - start_time

        # Mark all agents as done
        for i in range(4):
            update_agent_card(i, "done")

        progress_bar.progress(100)
        status_text.success(
            f"✅ Pipeline complete in {elapsed:.1f}s! "
            f"All {len(data['steps_completed'])} agents finished."
        )

        # ── Display Results ────────────────────────────────────────────────

        with tab_report:
            st.markdown('<div class="report-container">', unsafe_allow_html=True)
            st.markdown(data["final_report"])
            st.markdown('</div>', unsafe_allow_html=True)

            st.markdown("")
            col_dl, col_copy = st.columns(2)
            with col_dl:
                st.download_button(
                    label="⬇️ Download Report (.md)",
                    data=data["final_report"],
                    file_name="marketing_intelligence_report.md",
                    mime="text/markdown",
                    use_container_width=True,
                )
            with col_copy:
                st.download_button(
                    label="📋 Download as Text",
                    data=data["final_report"],
                    file_name="marketing_intelligence_report.txt",
                    mime="text/plain",
                    use_container_width=True,
                )

        with tab_research:
            st.markdown("### 🔍 Raw Research Data")
            st.markdown(data["research_data"])

        with tab_insights:
            st.markdown("### 📊 Analyst Insights")
            st.markdown(data["insights"])

        with tab_strategy:
            st.markdown("### 🧠 Strategy Recommendations")
            st.markdown(data["strategy"])

        # ── Metrics Row ────────────────────────────────────────────────────

        st.markdown("---")
        m1, m2, m3, m4 = st.columns(4)
        with m1:
            st.metric("Agents Run", len(data["steps_completed"]))
        with m2:
            st.metric("Pipeline Time", f"{elapsed:.1f}s")
        with m3:
            st.metric("Status", "✅ Complete")
        with m4:
            st.metric("Query Length", f"{len(query.split())} words")

    except httpx.ConnectError:
        status_text.error(
            "❌ Cannot connect to API. Make sure FastAPI is running:\n\n"
            "```\npython app.py\n```"
        )
        for i in range(4):
            update_agent_card(i, "")
        progress_bar.empty()

    except httpx.ReadTimeout:
        status_text.error(
            "⏱️ Request timed out. The LLM might be overloaded — try again."
        )
        progress_bar.empty()

    except Exception as e:
        status_text.error(f"❌ Error: {str(e)}")
        progress_bar.empty()

elif run_btn and not query.strip():
    st.warning("⚠️ Please enter a marketing query first.")

# ── Footer ────────────────────────────────────────────────────────────────────

st.markdown("---")
st.markdown(
    "<p style='text-align:center; color:#555; font-size:0.8rem; padding: 1rem 0;'>"
    "Marketing Intelligence System · Built with LangGraph + FastAPI + Streamlit · "
    "Multi-Agent AI Pipeline"
    "</p>",
    unsafe_allow_html=True,
)
