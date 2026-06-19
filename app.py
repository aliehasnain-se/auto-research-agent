import streamlit as st
import time
from datetime import date
from pipeline import run_research_pipeline

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Auto Research Agent",
    page_icon="🖋",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── CSS ───────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@600;700;800&family=IBM+Plex+Mono:wght@400;500;600&family=IBM+Plex+Sans:wght@300;400;500&display=swap');

:root {
    --bp-bg: #0c2540;
    --bp-bg-deep: #081a30;
    --ink: #eaf4ff;
    --ink-dim: #82a9c9;
    --ink-faint: #4c6f8c;
    --cyan: #6ec6ff;
    --cyan-dim: rgba(110,198,255,0.28);
    --redline: #ff5d4a;
    --approved: #7be8a4;
    --paper: rgba(255,255,255,0.035);
    --paper-strong: rgba(255,255,255,0.065);
}

html, body, [class*="css"] {
    font-family: 'IBM Plex Sans', sans-serif;
    color: var(--ink);
}

.stApp {
    background: var(--bp-bg);
    background-image:
        linear-gradient(rgba(255,255,255,0.05) 1px, transparent 1px),
        linear-gradient(90deg, rgba(255,255,255,0.05) 1px, transparent 1px),
        linear-gradient(rgba(255,255,255,0.025) 1px, transparent 1px),
        linear-gradient(90deg, rgba(255,255,255,0.025) 1px, transparent 1px),
        radial-gradient(ellipse 75% 50% at 18% -10%, rgba(110,198,255,0.10) 0%, transparent 60%),
        radial-gradient(ellipse 60% 40% at 85% 105%, rgba(110,198,255,0.06) 0%, transparent 55%);
    background-size: 88px 88px, 88px 88px, 22px 22px, 22px 22px, auto, auto;
}

#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 2rem 3rem 3rem; max-width: 1200px; }

/* ── corner bracket frame, used on input / report / feedback panels ── */
.bracket { position: relative; }
.bracket::before, .bracket::after {
    content: ''; position: absolute; width: 14px; height: 14px;
}
.bracket::before { top: -1px; left: -1px; border-top: 2px solid var(--cyan); border-left: 2px solid var(--cyan); }
.bracket::after   { bottom: -1px; right: -1px; border-bottom: 2px solid var(--cyan); border-right: 2px solid var(--cyan); }

/* ── Hero ── */
.hero {
    text-align: center;
    padding: 3rem 0 2rem;
    position: relative;
}
.hero::before, .hero::after {
    content: '+';
    position: absolute; top: -0.4rem;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 1.1rem;
    color: var(--cyan-dim);
}
.hero::before { left: 0; }
.hero::after  { right: 0; }
.hero-eyebrow {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.68rem;
    font-weight: 500;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: var(--cyan);
    margin-bottom: 1rem;
}
.hero h1 {
    font-family: 'Big Shoulders Display', sans-serif;
    font-size: clamp(2.8rem, 6vw, 5.2rem);
    font-weight: 800;
    text-transform: uppercase;
    line-height: 0.95;
    letter-spacing: 0.01em;
    color: #f4f9ff;
    margin: 0 0 1rem;
}
.hero h1 span { color: var(--cyan); }
.hero-sub {
    font-size: 1.02rem;
    font-weight: 300;
    color: var(--ink-dim);
    max-width: 540px;
    margin: 0 auto;
    line-height: 1.65;
}

.divider {
    height: 1px;
    background-image: repeating-linear-gradient(90deg, var(--cyan-dim) 0 7px, transparent 7px 14px);
    opacity: 0.8;
    margin: 2rem 0;
}

/* ── Input card ── */
.input-card {
    background: var(--paper);
    border: 1px solid rgba(110,198,255,0.18);
    border-radius: 2px;
    padding: 2rem 2.3rem;
    margin-bottom: 2rem;
}

.stTextInput > div > div > input {
    background: var(--paper-strong) !important;
    border: 1px solid rgba(110,198,255,0.3) !important;
    border-radius: 2px !important;
    color: var(--ink) !important;
    font-family: 'IBM Plex Mono', monospace !important;
    font-size: 0.95rem !important;
    padding: 0.75rem 1rem !important;
    transition: border-color 0.2s, box-shadow 0.2s !important;
}
.stTextInput > div > div > input:focus {
    border-color: var(--cyan) !important;
    box-shadow: 0 0 0 3px rgba(110,198,255,0.14) !important;
}
.stTextInput > label {
    font-family: 'IBM Plex Mono', monospace !important;
    font-size: 0.7rem !important;
    letter-spacing: 0.18em !important;
    text-transform: uppercase !important;
    color: var(--cyan) !important;
    font-weight: 500 !important;
}

.stButton > button {
    background: transparent !important;
    color: var(--cyan) !important;
    font-family: 'IBM Plex Mono', monospace !important;
    font-weight: 600 !important;
    font-size: 0.85rem !important;
    letter-spacing: 0.14em !important;
    text-transform: uppercase !important;
    border: 1.5px solid var(--cyan) !important;
    border-radius: 2px !important;
    padding: 0.7rem 2.2rem !important;
    width: 100%;
    transition: background 0.15s, color 0.15s !important;
}
.stButton > button:hover {
    background: var(--cyan) !important;
    color: #061629 !important;
}

/* ── Pipeline rail + step cards ── */
.pipeline-track {
    position: relative;
    padding-left: 1.5rem;
}
.pipeline-track::before {
    content: '';
    position: absolute;
    left: 0.3rem; top: 0.5rem; bottom: 0.5rem;
    border-left: 1.5px dashed var(--cyan-dim);
}
.step-card {
    background: var(--paper);
    border: 1px solid rgba(255,255,255,0.08);
    border-left: 2px solid var(--ink-faint);
    border-radius: 2px;
    padding: 1.1rem 1.4rem;
    margin-bottom: 0.9rem;
    position: relative;
}
.step-card::after {
    content: '';
    position: absolute;
    left: -1.84rem; top: 1.25rem;
    width: 8px; height: 8px;
    background: var(--bp-bg);
    border: 1.5px solid var(--ink-faint);
    transform: rotate(45deg);
}
.step-card.active { border-left-color: var(--redline); background: rgba(255,93,74,0.045); }
.step-card.active::after {
    border-color: var(--redline); background: var(--redline);
    animation: pulseNode 1.6s ease-in-out infinite;
}
.step-card.done { border-left-color: var(--approved); background: rgba(123,232,164,0.04); }
.step-card.done::after { border-color: var(--approved); background: var(--approved); }

@keyframes pulseNode {
    0%, 100% { box-shadow: 0 0 0 0 rgba(255,93,74,0.55); }
    50%      { box-shadow: 0 0 0 5px rgba(255,93,74,0); }
}
@media (prefers-reduced-motion: reduce) {
    .step-card.active::after { animation: none; }
}

.step-header { display: flex; align-items: center; gap: 0.8rem; }
.step-num {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.66rem;
    letter-spacing: 0.1em;
    color: var(--cyan);
    opacity: 0.85;
}
.step-title {
    font-family: 'IBM Plex Sans', sans-serif;
    font-size: 0.92rem;
    font-weight: 500;
    color: var(--ink);
}
.step-status {
    margin-left: auto;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.64rem;
    letter-spacing: 0.1em;
    padding: 1px 7px;
    border-radius: 2px;
    display: inline-block;
}
.status-waiting { color: var(--ink-faint); border: 1px dashed var(--ink-faint); }
.status-running { color: var(--redline); border: 1px solid var(--redline); }
.status-done    { color: var(--approved); border: 1px solid var(--approved); transform: rotate(-3deg); }
.step-desc { font-family: 'IBM Plex Mono', monospace; font-size: 0.74rem; color: var(--ink-faint); margin-top: 0.35rem; }

/* ── Title block (drawing metadata strip) ── */
.title-block {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    border: 1px solid var(--cyan-dim);
    border-radius: 2px;
    background: var(--paper);
    margin: 0 0 1.8rem;
}
.tb-cell { padding: 0.75rem 1.1rem; border-right: 1px solid var(--cyan-dim); }
.tb-cell:last-child { border-right: none; }
.tb-label {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.6rem; letter-spacing: 0.16em; text-transform: uppercase;
    color: var(--ink-faint); margin-bottom: 0.25rem;
}
.tb-value {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.85rem; color: var(--ink);
}
@media (max-width: 700px) {
    .title-block { grid-template-columns: repeat(2, 1fr); }
    .tb-cell:nth-child(2) { border-right: none; }
}

/* ── Result panels ── */
.report-panel, .feedback-panel {
    background: var(--paper);
    border: 1px solid rgba(110,198,255,0.18);
    border-radius: 2px;
    padding: 2rem 2.4rem;
    margin-top: 1rem;
}
.panel-label {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    margin-bottom: 1.2rem;
    padding-bottom: 0.7rem;
}
.panel-label.cyan     { color: var(--cyan); border-bottom: 1px solid rgba(110,198,255,0.18); }
.panel-label.approved { color: var(--approved); border-bottom: 1px solid rgba(123,232,164,0.18); }

.raw-panel {
    background: rgba(255,255,255,0.02);
    border: 1px dashed var(--ink-faint);
    border-radius: 2px;
    padding: 1.5rem 1.8rem;
    margin-top: 0.5rem;
}
.raw-label {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.66rem;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: var(--cyan);
    margin-bottom: 0.8rem;
    padding-bottom: 0.6rem;
    border-bottom: 1px dashed rgba(110,198,255,0.2);
}
.raw-content {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.83rem;
    line-height: 1.75;
    color: #c3d7e8;
    white-space: pre-wrap;
    word-break: break-word;
}

.section-heading {
    font-family: 'Big Shoulders Display', sans-serif;
    font-size: 1.4rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.01em;
    color: var(--ink);
    margin: 1rem 0 1rem;
}

.notice {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.66rem;
    color: var(--ink-faint);
    text-align: center;
    margin-top: 3rem;
    letter-spacing: 0.08em;
    border-top: 1px dashed rgba(255,255,255,0.08);
    padding-top: 1.2rem;
}

/* download button */
.stDownloadButton > button {
    background: transparent !important;
    border: 1px solid var(--cyan-dim) !important;
    color: var(--cyan) !important;
    font-family: 'IBM Plex Mono', monospace !important;
    font-size: 0.74rem !important;
    letter-spacing: 0.1em !important;
    text-transform: uppercase;
    border-radius: 2px !important;
    padding: 0.5rem 1.2rem !important;
    margin-top: 1rem !important;
    width: auto !important;
}
.stDownloadButton > button:hover {
    background: rgba(110,198,255,0.08) !important;
}
</style>
""", unsafe_allow_html=True)


# ── Step card helper ──────────────────────────────────────────────────────────
def step_card(num, title, state, desc=""):
    status_map = {
        "waiting": ("PENDING", "status-waiting"),
        "running": ("REDLINE", "status-running"),
        "done":    ("APPROVED", "status-done"),
    }
    label, cls = status_map.get(state, ("", ""))
    card_cls = {"running": "active", "done": "done"}.get(state, "")
    st.markdown(f"""
    <div class="step-card {card_cls}">
        <div class="step-header">
            <span class="step-num">{num}</span>
            <span class="step-title">{title}</span>
            <span class="step-status {cls}">{label}</span>
        </div>
        {"<div class='step-desc'>" + desc + "</div>" if desc else ""}
    </div>
    """, unsafe_allow_html=True)


# ── Session state ─────────────────────────────────────────────────────────────
for key, default in [("results", {}), ("running", False), ("done", False), ("topic_val", "")]:
    if key not in st.session_state:
        st.session_state[key] = default


# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-eyebrow">[ Schematic No. AR-04 · Multi-Agent Pipeline ]</div>
    <h1>Auto Research <span>Agent</span></h1>
    <p class="hero-sub">
        Four agents — search, reader, writer, and critic — are wired into one
        pipeline. Give it a topic, and it drafts and reviews a complete
        research report.
    </p>
</div>
<div class="divider"></div>
""", unsafe_allow_html=True)


# ── Layout: input left | pipeline right ──────────────────────────────────────
col_input, col_spacer, col_pipeline = st.columns([5, 0.5, 4])

with col_input:
    st.markdown('<div class="input-card bracket">', unsafe_allow_html=True)
    topic = st.text_input(
        "Research Topic",
        placeholder="e.g. Quantum computing breakthroughs in 2025",
        key="topic_input",
    )
    run_btn = st.button("▸  Initiate Pipeline", use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with col_pipeline:
    st.markdown('<div class="section-heading">Pipeline</div>', unsafe_allow_html=True)
    r = st.session_state.results

    def step_state(key):
        steps = ["search", "reader", "writer", "critic"]
        if key in r:
            return "done"
        if st.session_state.running:
            for k in steps:
                if k not in r:
                    return "running" if k == key else "waiting"
        return "waiting"

    st.markdown('<div class="pipeline-track">', unsafe_allow_html=True)
    step_card("AGT-01", "Search Agent", step_state("search"), "Gathers recent web information")
    step_card("AGT-02", "Reader Agent", step_state("reader"), "Scrapes & extracts deep content")
    step_card("AGT-03", "Writer Chain", step_state("writer"), "Drafts the full research report")
    step_card("AGT-04", "Critic Chain", step_state("critic"), "Reviews & scores the report")
    st.markdown('</div>', unsafe_allow_html=True)


# ── Trigger ───────────────────────────────────────────────────────────────────
if run_btn:
    if not topic.strip():
        st.warning("Please enter a research topic first.")
    else:
        st.session_state.results  = {}
        st.session_state.running  = True
        st.session_state.done     = False
        st.session_state.topic_val = topic.strip()
        st.rerun()


# ── Pipeline execution ────────────────────────────────────────────────────────
if st.session_state.running and not st.session_state.done:
    topic_val = st.session_state.topic_val
    results   = {}

    with st.spinner("Search Agent is working…"):
        from agents import build_search_tool, build_reader_agent, writer_chain, critic_chain
        search_agent = build_search_tool()
        sr = search_agent.invoke({
            "messages": [("user", f"Find recent, reliable and detailed information about: {topic_val}")]
        })
        results["search"] = sr["messages"][-1].content
        st.session_state.results = dict(results)

    with st.spinner("Reader Agent is scraping top resources…"):
        reader_agent = build_reader_agent()
        rr = reader_agent.invoke({
            "messages": [("user",
                f"Based on the following search results about '{topic_val}', "
                f"pick the most relevant URL and scrape it for deeper content.\n\n"
                f"Search Results:\n{results['search']}"
            )]
        })
        results["reader"] = rr["messages"][-1].content
        st.session_state.results = dict(results)

    with st.spinner("Writer is drafting the report…"):
        research_combined = (
            f"SEARCH RESULTS:\n{results['search']}\n\n"
            f"DETAILED SCRAPED CONTENT:\n{results['reader']}"
        )
        results["writer"] = writer_chain.invoke({
            "topic": topic_val,
            "research": research_combined,
        })
        st.session_state.results = dict(results)

    with st.spinner("Critic is reviewing the report…"):
        results["critic"] = critic_chain.invoke({
            "report": results["writer"]
        })
        st.session_state.results = dict(results)

    st.session_state.running = False
    st.session_state.done    = True
    st.rerun()


# ── Results ───────────────────────────────────────────────────────────────────
r = st.session_state.results

if r:
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-heading">Results</div>', unsafe_allow_html=True)

    status_value = "APPROVED" if "critic" in r else ("DRAFTING" if "writer" in r else "IN PROGRESS")
    st.markdown(f"""
    <div class="title-block">
        <div class="tb-cell"><div class="tb-label">Project</div><div class="tb-value">{st.session_state.topic_val or "—"}</div></div>
        <div class="tb-cell"><div class="tb-label">Date</div><div class="tb-value">{date.today().strftime("%d.%m.%Y")}</div></div>
        <div class="tb-cell"><div class="tb-label">Drawn By</div><div class="tb-value">Auto Research Agent</div></div>
        <div class="tb-cell"><div class="tb-label">Status</div><div class="tb-value">{status_value}</div></div>
    </div>
    """, unsafe_allow_html=True)

    if "search" in r:
        with st.expander("Attachment A — Search Log (raw)", expanded=False):
            st.markdown(f"""
            <div class="raw-panel">
                <div class="raw-label">Search Agent Output</div>
                <div class="raw-content">{r["search"]}</div>
            </div>""", unsafe_allow_html=True)

    if "reader" in r:
        with st.expander("Attachment B — Source Extract (raw)", expanded=False):
            st.markdown(f"""
            <div class="raw-panel">
                <div class="raw-label">Reader Agent Output</div>
                <div class="raw-content">{r["reader"]}</div>
            </div>""", unsafe_allow_html=True)

    if "writer" in r:
        st.markdown('<div class="report-panel bracket"><div class="panel-label cyan">Attachment C — Final Report</div>', unsafe_allow_html=True)
        st.markdown(r["writer"])
        st.markdown("</div>", unsafe_allow_html=True)
        st.download_button(
            label="↓  Export Report (.md)",
            data=r["writer"],
            file_name=f"research_report_{int(time.time())}.md",
            mime="text/markdown",
        )

    if "critic" in r:
        st.markdown('<div class="feedback-panel bracket"><div class="panel-label approved">Attachment D — Review Notes</div>', unsafe_allow_html=True)
        st.markdown(r["critic"])
        st.markdown("</div>", unsafe_allow_html=True)


# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="notice">
    DWG NO. AR-2026 · REV A · MULTI-AGENT PIPELINE — LANGCHAIN + STREAMLIT
</div>
""", unsafe_allow_html=True)