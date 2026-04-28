"""pages/04_about.py – About Us page with project vision and team bios."""

import streamlit as st
from utils.styles import inject_global_css

inject_global_css()

st.markdown("""
<div style="padding:2.5rem 0 1rem;">
    <div style="display:inline-block; background:rgba(79,142,247,.1);
                border:1px solid rgba(79,142,247,.3); border-radius:999px;
                padding:.22rem .9rem; font-size:.76rem; letter-spacing:.1em;
                color:var(--accent2); font-family:'JetBrains Mono',monospace;
                margin-bottom:1rem;">
        THE TEAM
    </div>
    <h1 style="font-family:'Syne',sans-serif; font-size:2.8rem; font-weight:800;
               color:var(--text); margin:0 0 .6rem;">
        About the Project
    </h1>
    <p style="color:var(--muted); max-width:640px; line-height:1.75; font-size:1rem;">
        This system was designed and built as a final-year engineering project at
        <strong style="color:var(--text);">Thakur Shyamnarayan Engineering College</strong>,
        Mumbai, with the goal of demonstrating how classical NLP techniques combined with
        real-time web verification can combat the spread of misinformation at scale.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ── Project Vision ────────────────────────────────────────────────────────
st.markdown("""
<h2 style="font-family:'Syne',sans-serif; font-size:1.6rem; margin-bottom:1rem;">
    🎯 Project Vision
</h2>
""", unsafe_allow_html=True)

c1, c2 = st.columns(2, gap="large")
vision_points = [
    ("🌍", "Real-World Impact",
     "Misinformation costs lives. From vaccine hesitancy to election interference, "
     "the societal cost of fake news is immeasurable. We believe AI can help."),
    ("🏗", "Engineering Rigour",
     "Every design decision — from TF-IDF's max_df threshold to the Naïve Bayes "
     "alpha prior — is grounded in empirical validation on held-out test sets."),
    ("🔗", "Hybrid Verification",
     "No single model is infallible. By combining ML predictions with live "
     "API-sourced fact-checks we reduce false positives dramatically."),
    ("🔓", "Open & Explainable",
     "The pipeline is entirely transparent. Users can inspect the analysed text "
     "snippet, confidence score breakdown and external source citations."),
]
for i, (icon, title, body) in enumerate(vision_points):
    col = c1 if i % 2 == 0 else c2
    with col:
        st.markdown(f"""
        <div class="ncard">
            <div style="font-size:1.8rem; margin-bottom:.5rem;">{icon}</div>
            <h3 style="font-family:'Syne',sans-serif; font-size:1rem;
                       color:var(--text); margin:0 0 .4rem;">{title}</h3>
            <p style="color:var(--muted); font-size:.9rem; line-height:1.65; margin:0;">
                {body}
            </p>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("---")

# ── Team Bios ─────────────────────────────────────────────────────────────
st.markdown("""
<h2 style="font-family:'Syne',sans-serif; font-size:1.6rem; margin-bottom:.4rem;">
    👥 Meet the Team
</h2>
<p style="color:var(--muted); margin-bottom:1.8rem;">
    B.E. Computer Engineering · Thakur Shyamnarayan Engineering College · Batch 2024–25
</p>
""", unsafe_allow_html=True)

team = [
    {
        "name":    "Swapnil Maurya",
        "role":    "ML Engineer & Project Lead",
        "initials":"SM",
        "color":   "#00d4aa",
        "bio": (
            "Swapnil architected the core NLP pipeline — from raw CSV ingestion "
            "through TF-IDF vectorisation to the Multinomial Naïve Bayes classifier. "
            "He also implemented the joblib serialisation layer that makes the model "
            "load instantly on app start."
        ),
        "skills":  ["scikit-learn", "NLP", "TF-IDF", "Pandas", "Python"],
        "linkedin": "#",
        "github":   "#",
    },
    {
        "name":    "Mayank Rangade",
        "role":    "Full-Stack & API Integration",
        "initials":"MR",
        "color":   "#4f8ef7",
        "bio": (
            "Mayank built the multi-page Streamlit application, implemented the "
            "st.navigation routing, injected the custom CSS design system, and "
            "integrated the Google Fact Check Tools API with graceful fallback "
            "handling for rate-limited or unconfigured environments."
        ),
        "skills":  ["Streamlit", "REST APIs", "CSS", "Plotly", "BeautifulSoup"],
        "linkedin": "#",
        "github":   "#",
    },
    {
        "name":    "Ankit Thakur",
        "role":    "Data Engineer & QA",
        "initials":"AT",
        "color":   "#f5a623",
        "bio": (
            "Ankit curated and preprocessed the 40 000+ article dataset, conducted "
            "stratified cross-validation experiments to tune hyperparameters, and "
            "authored the confusion-matrix visualisations and methodology documentation "
            "that underpin the project's academic submission."
        ),
        "skills":  ["Data Cleaning", "Seaborn", "Matplotlib", "NumPy", "Evaluation"],
        "linkedin": "#",
        "github":   "#",
    },
]

t1, t2, t3 = st.columns(3, gap="large")
for col, member in zip([t1, t2, t3], team):
    with col:
        skills_html = "".join(f'<span class="pill">{s}</span>' for s in member["skills"])
        st.markdown(f"""
        <div class="ncard" style="text-align:center; min-height:400px; position:relative;
             border-top: 3px solid {member['color']};">
            <!-- avatar -->
            <div style="width:72px; height:72px; border-radius:50%;
                        background:{member['color']}22;
                        border:2px solid {member['color']};
                        display:flex; align-items:center; justify-content:center;
                        margin:0 auto 1rem;
                        font-family:'Syne',sans-serif; font-size:1.4rem;
                        font-weight:800; color:{member['color']};">
                {member['initials']}
            </div>
            <h3 style="font-family:'Syne',sans-serif; font-size:1.15rem;
                       color:var(--text); margin:0 0 .2rem;">{member['name']}</h3>
            <div style="font-size:.78rem; color:{member['color']};
                        font-family:'JetBrains Mono',monospace; letter-spacing:.08em;
                        text-transform:uppercase; margin-bottom:.9rem;">
                {member['role']}
            </div>
            <p style="color:var(--muted); font-size:.87rem; line-height:1.65;
                      text-align:left; margin-bottom:1rem;">
                {member['bio']}
            </p>
            <div style="text-align:left;">
                {skills_html}
            </div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("---")

# ── Institution ───────────────────────────────────────────────────────────
st.markdown("""
<div style="text-align:center; padding:1.5rem 0 2rem;">
    <div style="font-size:2.5rem; margin-bottom:.8rem;">🏛</div>
    <h3 style="font-family:'Syne',sans-serif; font-size:1.3rem;
               color:var(--text); margin:0 0 .3rem;">
        Thakur Shyamnarayan Engineering College
    </h3>
    <p style="color:var(--muted); font-size:.9rem;">
        Thakur Village, Kandivali (E), Mumbai – 400 101 &nbsp;·&nbsp; Maharashtra, India
    </p>
    <div style="margin-top:.6rem;">
        <span class="pill">B.E. Computer Engineering</span>
        <span class="pill">Final Year Project 2024–25</span>
        <span class="pill">Mumbai University</span>
    </div>
</div>
""", unsafe_allow_html=True)
