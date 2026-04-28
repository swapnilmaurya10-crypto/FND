"""pages/06_trending.py – Recent analyses feed with visual status badges."""

import pandas as pd
import streamlit as st
from utils.styles import inject_global_css

inject_global_css()

st.markdown("""
<div style="padding:2.5rem 0 1rem;">
    <div style="display:inline-block; background:rgba(0,212,170,.1);
                border:1px solid rgba(0,212,170,.3); border-radius:999px;
                padding:.22rem .9rem; font-size:.76rem; letter-spacing:.1em;
                color:var(--accent); font-family:'JetBrains Mono',monospace;
                margin-bottom:1rem;">
        LIVE FEED
    </div>
    <h1 style="font-family:'Syne',sans-serif; font-size:2.8rem; font-weight:800;
               color:var(--text); margin:0 0 .5rem;">
        Recent Analyses
    </h1>
    <p style="color:var(--muted); max-width:540px; line-height:1.7;">
        Headlines processed in this session appear here.
        Run the <a href="/Detection_Hub" style="color:var(--accent);">Detection Hub</a>
        to populate the feed.
    </p>
</div>
""", unsafe_allow_html=True)
st.markdown("---")

# ── seed demo rows if session history is empty ────────────────────────────
DEMO_ROWS = [
    {"headline": "Scientists discover new treatment for Alzheimer's disease using…",
     "verdict": "REAL",  "confidence": 91.3},
    {"headline": "Government secretly replaced drinking water with mind-control drug…",
     "verdict": "FAKE",  "confidence": 97.8},
    {"headline": "Stock market hits record high as inflation fears ease…",
     "verdict": "REAL",  "confidence": 88.5},
    {"headline": "Alien spacecraft lands in Central Park; NASA silent…",
     "verdict": "FAKE",  "confidence": 99.1},
    {"headline": "New study links ultra-processed food to depression risk…",
     "verdict": "REAL",  "confidence": 84.2},
    {"headline": "5G towers cause cancer, leaked government memo reveals…",
     "verdict": "FAKE",  "confidence": 96.4},
    {"headline": "Local municipality announces infrastructure upgrade plan…",
     "verdict": "REAL",  "confidence": 78.9},
    {"headline": "Celebrity couple secretly married in secret ceremony we made up…",
     "verdict": "FAKE",  "confidence": 85.0},
]

history = st.session_state.get("history", [])
all_rows = history + DEMO_ROWS   # live session first, then demo

# ── filters ───────────────────────────────────────────────────────────────
filt_col, srch_col = st.columns([1, 3], gap="medium")
with filt_col:
    filter_val = st.selectbox("Filter by", ["All", "REAL", "FAKE"], key="tf_filt")
with srch_col:
    search_q = st.text_input("Search headlines", placeholder="Type to filter…",
                              label_visibility="collapsed", key="tf_search")

filtered = [
    r for r in all_rows
    if (filter_val == "All" or r["verdict"] == filter_val)
    and (not search_q or search_q.lower() in r["headline"].lower())
]

st.markdown(f"""
<p style="color:var(--muted); font-size:.85rem; margin:.4rem 0 1.2rem;">
    Showing <strong style="color:var(--text);">{len(filtered)}</strong> result(s)
</p>
""", unsafe_allow_html=True)

# ── render rows ───────────────────────────────────────────────────────────
for row in filtered:
    label      = row["verdict"]
    conf       = row["confidence"]
    badge_cls  = "badge-real" if label == "REAL" else "badge-fake"
    badge_lbl  = "✓ Verified" if label == "REAL" else "✗ Debunked"
    bar_color  = "var(--accent)" if label == "REAL" else "var(--danger)"

    st.markdown(f"""
    <div class="ncard" style="display:flex; align-items:center; gap:1.2rem;
         padding:1rem 1.4rem;">
        <!-- status indicator -->
        <div style="width:6px; height:48px; border-radius:3px;
                    background:{bar_color}; flex-shrink:0;"></div>

        <!-- headline text -->
        <div style="flex:1; min-width:0;">
            <div style="font-size:.95rem; color:var(--text); line-height:1.5;
                        white-space:nowrap; overflow:hidden; text-overflow:ellipsis;">
                {row['headline']}
            </div>
            <div style="margin-top:.35rem;">
                <span class="badge {badge_cls}">{badge_lbl}</span>
                <span style="color:var(--muted); font-size:.78rem;
                             font-family:'JetBrains Mono',monospace;
                             margin-left:.6rem;">confidence {conf}%</span>
            </div>
        </div>

        <!-- mini confidence bar -->
        <div style="width:80px; flex-shrink:0;">
            <div style="background:var(--border); border-radius:4px;
                        height:6px; overflow:hidden;">
                <div style="width:{conf}%; background:{bar_color};
                             height:100%; border-radius:4px;"></div>
            </div>
            <div style="text-align:right; font-size:.72rem;
                        color:var(--muted); margin-top:.25rem;
                        font-family:'JetBrains Mono',monospace;">
                {conf}%
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

if not filtered:
    st.info("No results match the current filter / search.")

# ── summary metrics ───────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("---")
st.markdown("""
<h3 style="font-family:'Syne',sans-serif; font-size:1.1rem;
           color:var(--muted); margin-bottom:1rem;">Session Summary</h3>
""", unsafe_allow_html=True)

total = len(all_rows)
real  = sum(1 for r in all_rows if r["verdict"] == "REAL")
fake  = total - real
avg_c = sum(r["confidence"] for r in all_rows) / total if total else 0

m1, m2, m3, m4 = st.columns(4)
m1.metric("Total Analysed", total)
m2.metric("Verified Real",  real)
m3.metric("Flagged Fake",   fake)
m4.metric("Avg Confidence", f"{avg_c:.1f}%")
