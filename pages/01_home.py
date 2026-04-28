"""pages/01_home.py – Hero landing page."""

import streamlit as st
from utils.styles import inject_global_css

inject_global_css()

# ── Hero ──────────────────────────────────────────────────────────────────
st.markdown("""
<div style="text-align:center; padding: 4rem 1rem 2rem;">
    <div style="display:inline-block; background:rgba(0,212,170,.1);
                border:1px solid rgba(0,212,170,.3); border-radius:999px;
                padding:.25rem 1rem; font-size:.78rem; letter-spacing:.1em;
                color:var(--accent); font-family:'JetBrains Mono',monospace;
                margin-bottom:1.4rem;">
        ⚡ POWERED BY NLP &amp; MACHINE LEARNING
    </div>
    <h1 style="font-family:'Syne',sans-serif; font-size:clamp(2.4rem,6vw,4.8rem);
               font-weight:800; line-height:1.08; color:var(--text); margin:0 0 1rem;">
        Detect Misinformation<br>
        <span style="color:var(--accent);">Before It Spreads.</span>
    </h1>
    <p style="font-size:1.15rem; color:var(--muted); max-width:580px;
              margin:0 auto 2.5rem; line-height:1.7;">
        An AI-powered system using Multinomial Naive Bayes and TF-IDF vectorisation
        to classify news as real or fabricated — verified against live fact-check databases.
    </p>
</div>
""", unsafe_allow_html=True)

# CTA buttons
col1, col2, col3 = st.columns([2, 1, 1, ], gap="small")
# centre trick
_, c1, c2, _ = st.columns([2, 1.2, 1.2, 2])
with c1:
    if st.button("🔎  Open Detection Hub", use_container_width=True):
        st.switch_page("pages/03_detection_hub.py")
with c2:
    if st.button("📖  Learn More", use_container_width=True):
        st.switch_page("pages/05_methodology.py")

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("---")

# ── Value Proposition ─────────────────────────────────────────────────────
st.markdown("""
<h2 style="text-align:center; font-family:'Syne',sans-serif;
           font-size:1.6rem; margin-bottom:2rem;">
    Why <span style="color:var(--accent);">trust us?</span>
</h2>
""", unsafe_allow_html=True)

c1, c2, c3 = st.columns(3, gap="large")

cards = [
    ("⚡", "Lightning Speed",
     "Results in under a second. Our TF-IDF pipeline processes full articles "
     "in milliseconds — no waiting, no lag."),
    ("🎯", "High Accuracy",
     "Trained on 40 000+ labelled articles. Our Multinomial Naive Bayes model "
     "consistently achieves >93% accuracy on held-out test sets."),
    ("🌐", "Hybrid Cross-Referencing",
     "Every verdict is cross-checked against the Google Fact Check Tools API, "
     "sourcing 10 000+ verified publisher reviews in real time."),
]

for col, (icon, title, body) in zip([c1, c2, c3], cards):
    with col:
        st.markdown(f"""
        <div class="ncard" style="text-align:center; min-height:220px;">
            <div style="font-size:2.4rem; margin-bottom:.7rem;">{icon}</div>
            <h3 style="font-family:'Syne',sans-serif; font-size:1.1rem;
                       margin:0 0 .6rem; color:var(--text);">{title}</h3>
            <p style="color:var(--muted); font-size:.92rem; line-height:1.65;
                      margin:0;">{body}</p>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("---")

# ── Stats strip ───────────────────────────────────────────────────────────
st.markdown("""
<h2 style="text-align:center; font-family:'Syne',sans-serif;
           font-size:1.4rem; margin-bottom:1.8rem; color:var(--muted);">
    By the numbers
</h2>
""", unsafe_allow_html=True)

s1, s2, s3, s4 = st.columns(4)
stats = [
    ("40 000+", "Training articles"),
    ("93 %+",   "Model accuracy"),
    ("< 1 s",   "Avg. response time"),
    ("10 000+", "Fact-check sources"),
]
for col, (val, lbl) in zip([s1, s2, s3, s4], stats):
    with col:
        st.markdown(f"""
        <div style="text-align:center; padding:1rem 0;">
            <div style="font-family:'Syne',sans-serif; font-size:2rem;
                        font-weight:800; color:var(--accent);">{val}</div>
            <div style="font-size:.85rem; color:var(--muted); margin-top:.2rem;">{lbl}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

# ── footer ────────────────────────────────────────────────────────────────
st.markdown("""
<div style="text-align:center; color:var(--muted); font-size:.8rem;
            border-top:1px solid var(--border); padding-top:1.5rem;">
    Built by <strong style="color:var(--text);">Swapnil Maurya, Mayank Rangade &amp; Ankit Thakur</strong>
    &nbsp;·&nbsp; Thakur Shyamnarayan Engineering College
    &nbsp;·&nbsp; 2024–25
</div>
""", unsafe_allow_html=True)
