"""
app.py  –  Central router for the Fake News Detector application.
           Uses st.navigation / st.Page (Streamlit ≥ 1.36).
"""

import streamlit as st
from utils.styles import inject_global_css
from model import train_model

# ── page config (must be first Streamlit call) ───────────────────────────
st.set_page_config(
    page_title  = "Fake News Detector · AI-Powered NLP",
    page_icon   = "🛡",
    layout      = "wide",
    initial_sidebar_state = "expanded",
)

inject_global_css()

# ── bootstrap model into session (shared across all pages) ───────────────
@st.cache_resource(show_spinner=False)
def _load_model():
    return train_model()

with st.spinner("⚡ Initialising AI model…"):
    model, vectorizer, accuracy, cm = _load_model()

st.session_state["model"]      = model
st.session_state["vectorizer"] = vectorizer
st.session_state["accuracy"]   = accuracy
st.session_state["cm"]         = cm

# ── default session vars ─────────────────────────────────────────────────
st.session_state.setdefault("logged_in",  False)
st.session_state.setdefault("user_name",  "Guest")
st.session_state.setdefault("user_email", "")
st.session_state.setdefault("history",    [])   # recent analyses

# ── page definitions ─────────────────────────────────────────────────────
pages = [
    st.Page("pages/01_home.py",         title="Home",              icon="🏠", default=True),
    st.Page("pages/02_login.py",        title="Login / Register",  icon="🔐"),
    st.Page("pages/03_detection_hub.py",title="Detection Hub",     icon="🔎"),
    st.Page("pages/04_about.py",        title="About Us",          icon="👥"),
    st.Page("pages/05_methodology.py",  title="Methodology",       icon="🧪"),
    st.Page("pages/06_trending.py",     title="Recent Analyses",   icon="📰"),
    st.Page("pages/07_help.py",         title="Help & Resources",  icon="❓"),
    st.Page("pages/08_contact.py",      title="Contact & Feedback",icon="✉"),
]

pg = st.navigation(pages)
pg.run()
