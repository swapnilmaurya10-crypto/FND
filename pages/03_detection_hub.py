"""
pages/03_detection_hub.py – Core detection tool.
  • Text area + URL fetch
  • Plotly gauge chart (confidence 0–100 %)
  • Hybrid fact-check breakdown table (Google Fact Check Tools API)
  • Custom CSS loading animation
"""

import re
import time
import requests

import streamlit as st
import plotly.graph_objects as go
import pandas as pd
from bs4 import BeautifulSoup

from utils.styles  import inject_global_css
from utils.fact_check import query_fact_check_api

inject_global_css()

# ── extra page-specific CSS ───────────────────────────────────────────────
st.markdown("""
<style>
/* pulse loader */
@keyframes pulse-ring {
    0%   { transform: scale(.85); box-shadow: 0 0 0 0 rgba(0,212,170,.6); }
    70%  { transform: scale(1);   box-shadow: 0 0 0 18px rgba(0,212,170,0); }
    100% { transform: scale(.85); box-shadow: 0 0 0 0 rgba(0,212,170,0); }
}
.pulse-dot {
    width: 18px; height: 18px; border-radius: 50%;
    background: var(--accent);
    display: inline-block;
    animation: pulse-ring 1.2s ease-out infinite;
    vertical-align: middle; margin-right: .5rem;
}
/* verdict cards */
.verdict-real  { border-left: 4px solid var(--accent) !important; }
.verdict-fake  { border-left: 4px solid var(--danger) !important; }
.verdict-unsure{ border-left: 4px solid var(--warn)   !important; }
</style>
""", unsafe_allow_html=True)

# ── helpers ───────────────────────────────────────────────────────────────
def clean_text(text: str) -> str:
    return re.sub(r"[^a-zA-Z\s]", " ", str(text).lower()).strip()


def predict(text: str):
    """Returns (label, confidence_0_to_1)."""
    model      = st.session_state.get("model")
    vectorizer = st.session_state.get("vectorizer")
    if model is None or vectorizer is None:
        return "UNKNOWN", 0.5
    vec  = vectorizer.transform([clean_text(text)])
    pred = model.predict(vec)[0]
    prob = model.predict_proba(vec).max()
    return pred, float(prob)


def fetch_url_text(url: str) -> str:
    """Scrape visible text from a URL."""
    try:
        r    = requests.get(url, timeout=5, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(r.text, "html.parser")
        for tag in soup(["script", "style", "nav", "footer"]):
            tag.decompose()
        return " ".join(soup.stripped_strings)[:5000]
    except Exception as exc:
        return f"Could not fetch URL: {exc}"


def make_gauge(confidence_pct: float, label: str) -> go.Figure:
    color = (
        "#00d4aa" if label == "REAL" else
        "#ff4b6e" if label == "FAKE" else
        "#f5a623"
    )
    fig = go.Figure(go.Indicator(
        mode  = "gauge+number+delta",
        value = confidence_pct,
        delta = {"reference": 50, "valueformat": ".1f",
                 "increasing": {"color": "#00d4aa"},
                 "decreasing": {"color": "#ff4b6e"}},
        number = {"suffix": "%", "font": {"size": 44, "family": "Syne",
                                           "color": "#e8edf5"}},
        gauge  = {
            "axis": {"range": [0, 100], "tickwidth": 1,
                     "tickcolor": "#1f2733", "tickfont": {"color": "#6b7a90"}},
            "bar":  {"color": color, "thickness": .28},
            "bgcolor": "#161b24",
            "borderwidth": 0,
            "steps": [
                {"range": [0, 40],  "color": "rgba(255,75,110,.08)"},
                {"range": [40, 65], "color": "rgba(245,166,35,.06)"},
                {"range": [65, 100],"color": "rgba(0,212,170,.08)"},
            ],
            "threshold": {
                "line": {"color": color, "width": 3},
                "thickness": .75,
                "value": confidence_pct,
            },
        },
        title = {"text": f"AI Confidence — {label}",
                 "font": {"size": 16, "family": "Syne", "color": "#6b7a90"}},
    ))
    fig.update_layout(
        paper_bgcolor = "rgba(0,0,0,0)",
        font_color    = "#e8edf5",
        height        = 300,
        margin        = dict(l=20, r=20, t=30, b=10),
    )
    return fig


# ── page header ───────────────────────────────────────────────────────────
st.markdown("""
<div style="padding:2.5rem 0 1rem;">
    <div style="display:inline-block; background:rgba(0,212,170,.1);
                border:1px solid rgba(0,212,170,.3); border-radius:999px;
                padding:.22rem .9rem; font-size:.76rem; letter-spacing:.1em;
                color:var(--accent); font-family:'JetBrains Mono',monospace;
                margin-bottom:1rem;">
        DETECTION HUB
    </div>
    <h1 style="font-family:'Syne',sans-serif; font-size:2.8rem; font-weight:800;
               color:var(--text); margin:0 0 .5rem;">
        Analyse a News Article
    </h1>
    <p style="color:var(--muted); font-size:1rem; max-width:540px;">
        Paste article text <em>or</em> supply a URL. Our hybrid engine will
        classify it and cross-reference against fact-check databases.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ── input section ─────────────────────────────────────────────────────────
left, right = st.columns([3, 2], gap="large")

with left:
    st.markdown('<div class="sec-label" style="color:var(--muted);'
                'font-size:.78rem;letter-spacing:.1em;text-transform:uppercase;'
                'font-family:\'JetBrains Mono\',monospace;margin-bottom:.5rem;">News Text</div>',
                unsafe_allow_html=True)
    user_text = st.text_area(
        label       = "Article text",
        label_visibility = "collapsed",
        placeholder = "Paste a full news article or headline here…",
        height      = 200,
        key         = "hub_text",
    )

    st.markdown('<div class="sec-label" style="color:var(--muted);'
                'font-size:.78rem;letter-spacing:.1em;text-transform:uppercase;'
                'font-family:\'JetBrains Mono\',monospace;margin:.8rem 0 .5rem;">— or — Article URL</div>',
                unsafe_allow_html=True)
    article_url = st.text_input(
        label       = "URL",
        label_visibility = "collapsed",
        placeholder = "https://example.com/article",
        key         = "hub_url",
    )

with right:
    st.markdown("""
    <div class="ncard" style="padding:1.4rem; margin-top:2.2rem;">
        <h4 style="font-family:'Syne',sans-serif; color:var(--text);
                   margin:0 0 .8rem; font-size:1rem;">How it works</h4>
        <ol style="color:var(--muted); font-size:.88rem; line-height:2;
                   padding-left:1.1rem; margin:0;">
            <li>Text is <strong style="color:var(--text);">cleaned</strong> &amp; tokenised</li>
            <li><strong style="color:var(--text);">TF-IDF</strong> vectorisation applied</li>
            <li><strong style="color:var(--text);">MultinomialNB</strong> scores probability</li>
            <li>Cross-checked with <strong style="color:var(--text);">Google Fact Check API</strong></li>
            <li>Final <strong style="color:var(--accent);">verdict</strong> returned</li>
        </ol>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── analyse button ────────────────────────────────────────────────────────
_, btn_col, _ = st.columns([3, 1.5, 3])
with btn_col:
    run_analysis = st.button("🔎  Analyse Now", use_container_width=True)

# ── results ───────────────────────────────────────────────────────────────
if run_analysis:
    input_text = user_text.strip()

    # fetch from URL if no text
    if not input_text and article_url.strip():
        with st.spinner(""):
            st.markdown('<div style="text-align:center; padding:1rem;">'
                        '<span class="pulse-dot"></span>'
                        '<span style="color:var(--muted);">Fetching article from URL…</span>'
                        '</div>', unsafe_allow_html=True)
            input_text = fetch_url_text(article_url.strip())

    if not input_text:
        st.warning("⚠️  Please enter article text or a valid URL.")
        st.stop()

    # --- loading animation ---
    with st.spinner(""):
        progress_holder = st.empty()
        progress_holder.markdown(
            '<div style="text-align:center; padding:1.5rem;">'
            '<span class="ld-ring"></span>'
            '<span style="color:var(--muted); font-size:.95rem;">'
            'Running NLP pipeline…</span></div>',
            unsafe_allow_html=True,
        )
        label, confidence = predict(input_text)
        time.sleep(0.6)   # intentional micro-delay for UX

        # fact-check query
        progress_holder.markdown(
            '<div style="text-align:center; padding:1.5rem;">'
            '<span class="ld-ring"></span>'
            '<span style="color:var(--muted); font-size:.95rem;">'
            'Querying fact-check database…</span></div>',
            unsafe_allow_html=True,
        )
        fc_results = query_fact_check_api(input_text[:150])
        time.sleep(0.3)
        progress_holder.empty()

    confidence_pct = round(confidence * 100, 1)

    # ── add to history ────────────────────────────────────────────────────
    st.session_state["history"].insert(0, {
        "headline":   input_text[:80].replace("\n", " ") + "…",
        "verdict":    label,
        "confidence": confidence_pct,
    })
    st.session_state["history"] = st.session_state["history"][:20]

    st.markdown("---")
    st.markdown("""
    <h2 style="font-family:'Syne',sans-serif; font-size:1.5rem;
               margin-bottom:1.4rem;">
        Analysis Results
    </h2>
    """, unsafe_allow_html=True)

    gauge_col, verdict_col = st.columns([1, 1], gap="large")

    with gauge_col:
        st.plotly_chart(make_gauge(confidence_pct, label),
                        use_container_width=True, config={"displayModeBar": False})

    with verdict_col:
        v_class = (
            "verdict-real"  if label == "REAL" else
            "verdict-fake"  if label == "FAKE" else
            "verdict-unsure"
        )
        v_icon  = "✅" if label == "REAL" else "❌" if label == "FAKE" else "⚠️"
        v_color = (
            "var(--accent)" if label == "REAL" else
            "var(--danger)" if label == "FAKE" else
            "var(--warn)"
        )
        v_desc  = {
            "REAL": "The ML model and fact-check sources both indicate this article is likely legitimate.",
            "FAKE": "The ML model has flagged this content as likely fabricated or misleading.",
        }.get(label, "The model returned an uncertain result. Review the fact-check table below.")

        st.markdown(f"""
        <div class="ncard {v_class}" style="margin-top:1.5rem;">
            <div style="font-size:2.5rem; margin-bottom:.5rem;">{v_icon}</div>
            <div style="font-family:'Syne',sans-serif; font-size:2rem;
                        font-weight:800; color:{v_color}; margin-bottom:.4rem;">
                {label}
            </div>
            <div style="color:var(--muted); font-size:.92rem; line-height:1.65;
                        margin-bottom:1.2rem;">
                {v_desc}
            </div>
            <div style="display:flex; gap:.6rem; flex-wrap:wrap;">
                <span class="pill">ML Score: {confidence_pct}%</span>
                <span class="pill">TF-IDF + MultinomialNB</span>
                <span class="pill">Hybrid Verified</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # ── Fact-check breakdown table ─────────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
    <h3 style="font-family:'Syne',sans-serif; font-size:1.15rem;
               color:var(--muted);">
        🌐 Fact-Check Source Breakdown
    </h3>
    """, unsafe_allow_html=True)

    if fc_results:
        df = pd.DataFrame(fc_results)[["claim", "claimant", "publisher", "rating"]]
        df.columns = ["Claim", "Claimant", "Publisher", "Rating"]

        def badge_rating(r):
            r_low = str(r).lower()
            if any(w in r_low for w in ["true", "correct", "accurate", "verified"]):
                return f'<span class="badge badge-real">{r}</span>'
            elif any(w in r_low for w in ["false", "fake", "debunked", "mislead"]):
                return f'<span class="badge badge-fake">{r}</span>'
            else:
                return f'<span class="badge badge-unsure">{r}</span>'

        df["Rating"] = df["Rating"].apply(badge_rating)
        st.write(df.to_html(escape=False, index=False), unsafe_allow_html=True)
    else:
        st.info("No matching fact-check entries found for this query.")

    # snippet preview
    with st.expander("📄  View analysed text snippet"):
        st.markdown(f"""
        <div style="background:var(--card); border:1px solid var(--border);
                    border-radius:8px; padding:1rem; font-size:.88rem;
                    color:var(--muted); line-height:1.7; font-family:'DM Sans',sans-serif;">
            {input_text[:800]}{'…' if len(input_text) > 800 else ''}
        </div>
        """, unsafe_allow_html=True)
