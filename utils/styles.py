"""utils/styles.py – Global CSS injected into every page."""
import streamlit as st


PALETTE = dict(
    bg       = "#0a0c10",
    surface  = "#111318",
    card     = "#161b24",
    border   = "#1f2733",
    accent   = "#00d4aa",
    accent2  = "#4f8ef7",
    danger   = "#ff4b6e",
    warn     = "#f5a623",
    text     = "#e8edf5",
    muted    = "#6b7a90",
)


def inject_global_css():
    st.markdown(f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&family=JetBrains+Mono:wght@400;600&display=swap');

    :root {{
        --bg:      {PALETTE['bg']};
        --surface: {PALETTE['surface']};
        --card:    {PALETTE['card']};
        --border:  {PALETTE['border']};
        --accent:  {PALETTE['accent']};
        --accent2: {PALETTE['accent2']};
        --danger:  {PALETTE['danger']};
        --warn:    {PALETTE['warn']};
        --text:    {PALETTE['text']};
        --muted:   {PALETTE['muted']};
    }}

    /* ── base ── */
    html, body, [data-testid="stAppViewContainer"], [data-testid="stApp"] {{
        background: var(--bg) !important;
        color: var(--text) !important;
        font-family: 'DM Sans', sans-serif !important;
    }}

    [data-testid="stSidebar"] {{
        background: var(--surface) !important;
        border-right: 1px solid var(--border) !important;
    }}

    /* ── headings ── */
    h1, h2, h3 {{
        font-family: 'Syne', sans-serif !important;
        color: var(--text) !important;
    }}

    /* ── buttons ── */
    .stButton > button {{
        background: transparent !important;
        border: 1px solid var(--accent) !important;
        color: var(--accent) !important;
        font-family: 'Syne', sans-serif !important;
        font-weight: 600 !important;
        letter-spacing: .06em !important;
        border-radius: 6px !important;
        padding: .55rem 1.4rem !important;
        transition: background .2s, color .2s, box-shadow .2s !important;
    }}
    .stButton > button:hover {{
        background: var(--accent) !important;
        color: var(--bg) !important;
        box-shadow: 0 0 18px rgba(0,212,170,.35) !important;
    }}

    /* ── primary CTA ── */
    .stButton > button[kind="primary"] {{
        background: var(--accent) !important;
        color: var(--bg) !important;
    }}

    /* ── text area / input ── */
    .stTextArea textarea, .stTextInput input {{
        background: var(--card) !important;
        border: 1px solid var(--border) !important;
        color: var(--text) !important;
        border-radius: 8px !important;
        font-family: 'DM Sans', sans-serif !important;
    }}
    .stTextArea textarea:focus, .stTextInput input:focus {{
        border-color: var(--accent) !important;
        box-shadow: 0 0 0 2px rgba(0,212,170,.18) !important;
    }}

    /* ── metrics ── */
    [data-testid="stMetricValue"] {{
        font-family: 'Syne', sans-serif !important;
        color: var(--accent) !important;
    }}

    /* ── expander ── */
    .streamlit-expanderHeader {{
        background: var(--card) !important;
        border: 1px solid var(--border) !important;
        border-radius: 8px !important;
        color: var(--text) !important;
        font-family: 'Syne', sans-serif !important;
    }}

    /* ── dataframe ── */
    .stDataFrame {{
        border: 1px solid var(--border) !important;
        border-radius: 10px !important;
        overflow: hidden !important;
    }}

    /* ── divider ── */
    hr {{ border-color: var(--border) !important; }}

    /* ── spinner overlay ── */
    @keyframes spin {{
        0%   {{ transform: rotate(0deg); }}
        100% {{ transform: rotate(360deg); }}
    }}
    .ld-ring {{
        display: inline-block;
        width: 40px; height: 40px;
        border: 3px solid var(--border);
        border-top-color: var(--accent);
        border-radius: 50%;
        animation: spin .8s linear infinite;
        vertical-align: middle;
        margin-right: .6rem;
    }}

    /* ── badge ── */
    .badge {{
        display: inline-block;
        padding: .18rem .65rem;
        border-radius: 999px;
        font-size: .72rem;
        font-weight: 700;
        letter-spacing: .07em;
        text-transform: uppercase;
        font-family: 'JetBrains Mono', monospace;
    }}
    .badge-real   {{ background: rgba(0,212,170,.15); color: var(--accent); border: 1px solid var(--accent); }}
    .badge-fake   {{ background: rgba(255,75,110,.15); color: var(--danger); border: 1px solid var(--danger); }}
    .badge-unsure {{ background: rgba(245,166,35,.15);  color: var(--warn);   border: 1px solid var(--warn); }}

    /* ── card ── */
    .ncard {{
        background: var(--card);
        border: 1px solid var(--border);
        border-radius: 14px;
        padding: 1.6rem 1.8rem;
        margin-bottom: 1rem;
        transition: border-color .2s;
    }}
    .ncard:hover {{ border-color: var(--accent); }}

    /* ── pill tag ── */
    .pill {{
        display: inline-block;
        background: rgba(79,142,247,.12);
        color: var(--accent2);
        border: 1px solid rgba(79,142,247,.3);
        border-radius: 999px;
        padding: .15rem .65rem;
        font-size: .72rem;
        font-family: 'JetBrains Mono', monospace;
        letter-spacing: .05em;
        margin: .1rem;
    }}
    </style>
    """, unsafe_allow_html=True)
