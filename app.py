import streamlit as st
import time
import sys
import io
from contextlib import redirect_stdout

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ResearchMind · Multi-Agent AI",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:ital,wght@0,400;0,500;1,400&family=DM+Sans:wght@300;400;500&display=swap');

/* ── reset & root ── */
*, *::before, *::after { box-sizing: border-box; }

html, body, .stApp {
    background: #0a0a0f;
    color: #e8e4dc;
    font-family: 'DM Sans', sans-serif;
}

/* ── hide streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 2rem 3rem 4rem; max-width: 1100px; }

/* ── hero header ── */
.hero {
    text-align: center;
    padding: 3.5rem 0 2.5rem;
    position: relative;
}
.hero::before {
    content: '';
    position: absolute;
    inset: 0;
    background: radial-gradient(ellipse 70% 50% at 50% 0%, rgba(99,255,180,0.07) 0%, transparent 70%);
    pointer-events: none;
}
.hero-label {
    font-family: 'DM Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 0.25em;
    text-transform: uppercase;
    color: #63ffb4;
    margin-bottom: 1rem;
}
.hero-title {
    font-family: 'Syne', sans-serif;
    font-size: clamp(2.4rem, 5vw, 4rem);
    font-weight: 800;
    line-height: 1.05;
    letter-spacing: -0.02em;
    color: #f0ece2;
    margin: 0 0 1rem;
}
.hero-title span { color: #63ffb4; }
.hero-sub {
    font-size: 1rem;
    color: #7c7870;
    max-width: 480px;
    margin: 0 auto;
    line-height: 1.65;
}

/* ── search box ── */
.stTextInput > div > div > input {
    background: #13131a !important;
    border: 1.5px solid #2a2a38 !important;
    border-radius: 10px !important;
    color: #e8e4dc !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 1rem !important;
    padding: 0.85rem 1.2rem !important;
    transition: border-color 0.2s;
}
.stTextInput > div > div > input:focus {
    border-color: #63ffb4 !important;
    box-shadow: 0 0 0 3px rgba(99,255,180,0.08) !important;
}
.stTextInput > label {
    font-family: 'DM Mono', monospace !important;
    font-size: 0.72rem !important;
    letter-spacing: 0.15em !important;
    text-transform: uppercase !important;
    color: #63ffb4 !important;
}

/* ── primary button ── */
.stButton > button {
    background: #63ffb4 !important;
    color: #0a0a0f !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.9rem !important;
    letter-spacing: 0.05em !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.75rem 2.2rem !important;
    transition: background 0.2s, transform 0.15s !important;
    cursor: pointer !important;
    width: 100% !important;
}
.stButton > button:hover {
    background: #4de8a0 !important;
    transform: translateY(-1px) !important;
}
.stButton > button:active { transform: translateY(0) !important; }

/* ── agent step cards ── */
.step-card {
    background: #13131a;
    border: 1.5px solid #1e1e2a;
    border-radius: 12px;
    padding: 1.2rem 1.4rem;
    margin-bottom: 1rem;
    display: flex;
    align-items: flex-start;
    gap: 1rem;
    transition: border-color 0.3s;
}
.step-card.active  { border-color: #63ffb4; }
.step-card.done    { border-color: #2a4a3a; background: #0f1a14; }
.step-card.pending { opacity: 0.4; }

.step-icon {
    width: 36px; height: 36px;
    border-radius: 8px;
    display: flex; align-items: center; justify-content: center;
    font-size: 1rem;
    flex-shrink: 0;
    background: #1e1e2a;
}
.step-card.active  .step-icon { background: rgba(99,255,180,0.15); }
.step-card.done    .step-icon { background: rgba(99,255,180,0.1); }

.step-body { flex: 1; }
.step-name {
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    font-size: 0.9rem;
    color: #e8e4dc;
    margin-bottom: 0.2rem;
}
.step-desc {
    font-size: 0.78rem;
    color: #5a5650;
    font-family: 'DM Mono', monospace;
}
.step-card.active  .step-desc { color: #63ffb4; }
.step-card.done    .step-desc { color: #3a6a52; }

.step-badge {
    font-family: 'DM Mono', monospace;
    font-size: 0.65rem;
    padding: 0.2rem 0.55rem;
    border-radius: 20px;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    flex-shrink: 0;
    align-self: center;
}
.badge-active  { background: rgba(99,255,180,0.15); color: #63ffb4; }
.badge-done    { background: rgba(99,255,180,0.08); color: #3a7a52; }
.badge-pending { background: #1a1a24; color: #3a3a4a; }

/* ── result panels ── */
.panel {
    background: #13131a;
    border: 1.5px solid #1e1e2a;
    border-radius: 14px;
    padding: 1.6rem 1.8rem;
    margin-top: 1.2rem;
}
.panel-header {
    display: flex; align-items: center; gap: 0.7rem;
    margin-bottom: 1.1rem;
    padding-bottom: 0.9rem;
    border-bottom: 1px solid #1e1e2a;
}
.panel-icon { font-size: 1.1rem; }
.panel-title {
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    font-size: 1rem;
    color: #e8e4dc;
}
.panel-tag {
    margin-left: auto;
    font-family: 'DM Mono', monospace;
    font-size: 0.62rem;
    color: #63ffb4;
    background: rgba(99,255,180,0.08);
    padding: 0.18rem 0.55rem;
    border-radius: 20px;
    letter-spacing: 0.12em;
    text-transform: uppercase;
}

/* ── raw content ── */
.raw-box {
    background: #0d0d12;
    border: 1px solid #1a1a24;
    border-radius: 8px;
    padding: 1rem 1.2rem;
    font-family: 'DM Mono', monospace;
    font-size: 0.74rem;
    color: #7c7870;
    white-space: pre-wrap;
    word-break: break-word;
    max-height: 320px;
    overflow-y: auto;
    line-height: 1.7;
}
.raw-box::-webkit-scrollbar { width: 4px; }
.raw-box::-webkit-scrollbar-track { background: #0d0d12; }
.raw-box::-webkit-scrollbar-thumb { background: #2a2a38; border-radius: 4px; }

/* ── report body ── */
.report-body {
    font-size: 0.92rem;
    line-height: 1.85;
    color: #ccc9c0;
}
.report-body h1, .report-body h2, .report-body h3 {
    font-family: 'Syne', sans-serif;
    color: #e8e4dc;
    margin-top: 1.4em;
}

/* ── feedback pills ── */
.feedback-body {
    font-size: 0.88rem;
    line-height: 1.8;
    color: #b0ada6;
}

/* ── divider ── */
.divider {
    border: none;
    border-top: 1px solid #1a1a24;
    margin: 2rem 0;
}

/* ── spinner override ── */
.stSpinner > div { border-top-color: #63ffb4 !important; }

/* ── error box ── */
.err-box {
    background: #1a0d0d;
    border: 1.5px solid #4a1a1a;
    border-radius: 10px;
    padding: 1rem 1.2rem;
    font-family: 'DM Mono', monospace;
    font-size: 0.78rem;
    color: #e07070;
}
</style>
""", unsafe_allow_html=True)

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-label">Multi-Agent · AI Research System</div>
    <h1 class="hero-title">Research<span>Mind</span></h1>
    <p class="hero-sub">Four specialised AI agents working in sequence — search, read, write, critique — to produce a polished research report on any topic.</p>
</div>
""", unsafe_allow_html=True)

st.markdown('<hr class="divider">', unsafe_allow_html=True)

# ── Input ─────────────────────────────────────────────────────────────────────
col_input, col_btn = st.columns([5, 1.2])
with col_input:
    topic = st.text_input("Research Topic", placeholder="e.g. Quantum computing applications in drug discovery …", label_visibility="visible")
with col_btn:
    st.markdown("<div style='height:28px'></div>", unsafe_allow_html=True)
    run = st.button("Run Pipeline", use_container_width=True)

# ── Agent step renderer ───────────────────────────────────────────────────────
STEPS = [
    ("🔍", "Search Agent",  "Querying Tavily for recent, reliable sources"),
    ("📖", "Reader Agent",  "Scraping and extracting top-3 URLs"),
    ("✍️", "Writer Chain",  "Drafting a structured research report"),
    ("🧠", "Critic Chain",  "Reviewing quality and suggesting improvements"),
]

def render_steps(active: int):
    """Render the 4 pipeline step cards. active=-1 means all pending, active=4 means all done."""
    html = ""
    for i, (icon, name, desc) in enumerate(STEPS):
        if i < active:
            cls, badge_cls, badge_txt = "done", "badge-done", "✓ Done"
        elif i == active:
            cls, badge_cls, badge_txt = "active", "badge-active", "● Running"
        else:
            cls, badge_cls, badge_txt = "pending", "badge-pending", "Waiting"
        html += f"""
        <div class="step-card {cls}">
            <div class="step-icon">{icon}</div>
            <div class="step-body">
                <div class="step-name">{name}</div>
                <div class="step-desc">{desc}</div>
            </div>
            <span class="step-badge {badge_cls}">{badge_txt}</span>
        </div>"""
    return html

def panel(icon, title, tag, body_html):
    return f"""
    <div class="panel">
        <div class="panel-header">
            <span class="panel-icon">{icon}</span>
            <span class="panel-title">{title}</span>
            <span class="panel-tag">{tag}</span>
        </div>
        {body_html}
    </div>"""

# ── Pipeline execution ────────────────────────────────────────────────────────
if run and topic.strip():
    try:
        from pipeline import run_research_pipeline
    except ImportError as e:
        st.markdown(f'<div class="err-box">⚠ Could not import pipeline.py — make sure all dependencies are installed and the file is in the same directory.<br><br>{e}</div>', unsafe_allow_html=True)
        st.stop()

    left, right = st.columns([1, 1.7], gap="large")

    with left:
        st.markdown("#### Pipeline Status")
        steps_placeholder = st.empty()

    with right:
        results_placeholder = st.empty()

    # ── Step 0: idle ──
    steps_placeholder.markdown(render_steps(-1), unsafe_allow_html=True)

    state = {}
    error = None

    try:
        # ── Step 1: Search ────────────────────────────────────────────────────
        steps_placeholder.markdown(render_steps(0), unsafe_allow_html=True)

        from tools import web_search
        with st.spinner(""):
            search_result = web_search.invoke(f"Find recent, reliable and detailed information about: {topic}")
        state["search_results"] = search_result

        steps_placeholder.markdown(render_steps(1), unsafe_allow_html=True)
        results_placeholder.markdown(
            panel("🔍", "Search Results", "Tavily",
                  f'<div class="raw-box">{search_result}</div>'),
            unsafe_allow_html=True)

        # ── Step 2: Reader ────────────────────────────────────────────────────
        import re
        urls = re.findall(r'URL:\s*(https?://[^\s]+)', search_result)

        if not urls:
            st.markdown('<div class="err-box">No URLs found in search results. Try a different topic.</div>', unsafe_allow_html=True)
            steps_placeholder.markdown(render_steps(4), unsafe_allow_html=True)
            st.stop()

        from tools import scrape_url
        all_scraped = ""
        progress_html = '<div class="raw-box">'
        prog_placeholder = st.empty()

        for i, url in enumerate(urls[:3], 1):
            steps_placeholder.markdown(render_steps(1), unsafe_allow_html=True)
            results_placeholder.markdown(
                panel("📖", f"Scraping URL {i}/3", "Reader",
                      f'<div class="raw-box">↳ {url}</div>'),
                unsafe_allow_html=True)

            scraped = scrape_url.invoke(url)
            all_scraped += f"\n\n===== SOURCE {i} =====\nURL: {url}\n\n{scraped}\n"

        state["scraped_content"] = all_scraped

        steps_placeholder.markdown(render_steps(2), unsafe_allow_html=True)
        results_placeholder.markdown(
            panel("📖", "Scraped Content", "3 Sources",
                  f'<div class="raw-box">{all_scraped[:3000]}{"…[truncated]" if len(all_scraped)>3000 else ""}</div>'),
            unsafe_allow_html=True)

        # ── Step 3: Writer ────────────────────────────────────────────────────
        steps_placeholder.markdown(render_steps(2), unsafe_allow_html=True)
        results_placeholder.markdown(
            panel("✍️", "Writer Agent", "Drafting…",
                  '<div class="raw-box">Composing research report from gathered data …</div>'),
            unsafe_allow_html=True)

        from agents import writer_chain
        research_combined = (
            f"SEARCH RESULTS:\n{state['search_results']}\n\n"
            f"DETAILED SCRAPED CONTENT:\n{state['scraped_content']}"
        )
        report = writer_chain.invoke({"topic": topic, "research": research_combined})
        state["report"] = report

        steps_placeholder.markdown(render_steps(3), unsafe_allow_html=True)
        results_placeholder.markdown(
            panel("✍️", "Research Report", "Draft",
                  f'<div class="report-body">{report}</div>'),
            unsafe_allow_html=True)

        # ── Step 4: Critic ────────────────────────────────────────────────────
        steps_placeholder.markdown(render_steps(3), unsafe_allow_html=True)
        results_placeholder.markdown(
            panel("🧠", "Critic Agent", "Reviewing…",
                  '<div class="raw-box">Analysing report quality …</div>'),
            unsafe_allow_html=True)

        from agents import critic_chain
        feedback = critic_chain.invoke({"report": state["report"]})
        state["feedback"] = feedback

        steps_placeholder.markdown(render_steps(4), unsafe_allow_html=True)

    except Exception as exc:
        error = exc
        steps_placeholder.markdown(render_steps(-1), unsafe_allow_html=True)
        results_placeholder.markdown(
            f'<div class="err-box">❌ Pipeline error:<br><br>{exc}</div>',
            unsafe_allow_html=True)

    # ── Final output ──────────────────────────────────────────────────────────
    if not error and state.get("report"):
        st.markdown('<hr class="divider">', unsafe_allow_html=True)
        st.markdown("#### Final Output")

        tab1, tab2, tab3, tab4 = st.tabs(["📄 Report", "🧠 Critic Feedback", "🔍 Search Results", "📖 Scraped Data"])

        with tab1:
            st.markdown(f'<div class="panel"><div class="report-body">{state["report"]}</div></div>', unsafe_allow_html=True)
            st.download_button("⬇ Download Report (.txt)", state["report"], file_name=f"{topic[:40].replace(' ','_')}_report.txt", mime="text/plain")

        with tab2:
            st.markdown(f'<div class="panel"><div class="feedback-body">{state.get("feedback","—")}</div></div>', unsafe_allow_html=True)

        with tab3:
            st.markdown(f'<div class="panel"><div class="raw-box">{state.get("search_results","—")}</div></div>', unsafe_allow_html=True)

        with tab4:
            st.markdown(f'<div class="panel"><div class="raw-box">{state.get("scraped_content","—")}</div></div>', unsafe_allow_html=True)

elif run and not topic.strip():
    st.markdown('<div class="err-box">Please enter a research topic before running the pipeline.</div>', unsafe_allow_html=True)

else:
    # ── Idle state ────────────────────────────────────────────────────────────
    st.markdown("#### Pipeline Overview")
    st.markdown(render_steps(-1), unsafe_allow_html=True)

    st.markdown("""
    <div style="margin-top:2rem; padding:1.4rem 1.6rem; background:#13131a; border:1.5px solid #1e1e2a; border-radius:12px;">
        <div style="font-family:'Syne',sans-serif; font-weight:700; font-size:0.85rem; color:#63ffb4; margin-bottom:0.7rem; letter-spacing:0.05em;">HOW IT WORKS</div>
        <div style="font-size:0.82rem; color:#6a6660; line-height:1.9; font-family:'DM Sans',sans-serif;">
            <b style="color:#9a9690">1 · Search</b> — Tavily fetches the latest, most relevant web results for your topic.<br>
            <b style="color:#9a9690">2 · Read</b> — The reader agent scrapes and extracts full content from the top 3 URLs.<br>
            <b style="color:#9a9690">3 · Write</b> — An LLM writer synthesises all gathered material into a structured report.<br>
            <b style="color:#9a9690">4 · Critique</b> — A critic LLM reviews the draft and provides actionable quality feedback.
        </div>
    </div>
    """, unsafe_allow_html=True) 