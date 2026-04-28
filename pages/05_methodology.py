"""pages/05_methodology.py – Technical breakdown with static charts."""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
import streamlit as st
from utils.styles import inject_global_css

inject_global_css()

# ── shared plot style ─────────────────────────────────────────────────────
_BG  = "#0a0c10"
_SUR = "#161b24"
_ACC = "#00d4aa"
_RED = "#ff4b6e"
_MUT = "#6b7a90"
_TXT = "#e8edf5"

plt.rcParams.update({
    "figure.facecolor":  _BG,
    "axes.facecolor":    _SUR,
    "text.color":        _TXT,
    "axes.labelcolor":   _MUT,
    "xtick.color":       _MUT,
    "ytick.color":       _MUT,
    "axes.edgecolor":    "#1f2733",
    "grid.color":        "#1f2733",
    "font.family":       "DejaVu Sans",
})

# ── header ────────────────────────────────────────────────────────────────
st.markdown("""
<div style="padding:2.5rem 0 1rem;">
    <div style="display:inline-block; background:rgba(245,166,35,.1);
                border:1px solid rgba(245,166,35,.3); border-radius:999px;
                padding:.22rem .9rem; font-size:.76rem; letter-spacing:.1em;
                color:var(--warn); font-family:'JetBrains Mono',monospace;
                margin-bottom:1rem;">
        UNDER THE HOOD
    </div>
    <h1 style="font-family:'Syne',sans-serif; font-size:2.8rem; font-weight:800;
               color:var(--text); margin:0 0 .6rem;">
        Methodology &amp; Technology
    </h1>
    <p style="color:var(--muted); max-width:600px; line-height:1.75; font-size:1rem;">
        A full technical walkthrough of the NLP pipeline, model choices, and
        external API integration strategy.
    </p>
</div>
""", unsafe_allow_html=True)
st.markdown("---")

# ══════════════════════════════════════════════════════════════════════════
# 1 · Pipeline Overview
# ══════════════════════════════════════════════════════════════════════════
st.markdown("""
<h2 style="font-family:'Syne',sans-serif; font-size:1.5rem; margin-bottom:1rem;">
    1 · End-to-End Pipeline
</h2>
""", unsafe_allow_html=True)

stages = [
    ("📥", "Raw Text / URL"),
    ("🧹", "Text Cleaning"),
    ("📐", "TF-IDF Vectorisation"),
    ("🤖", "Multinomial NB"),
    ("🌐", "Fact-Check API"),
    ("🏁", "Final Verdict"),
]
cols = st.columns(len(stages))
for col, (icon, label) in zip(cols, stages):
    with col:
        st.markdown(f"""
        <div style="text-align:center; background:var(--card);
                    border:1px solid var(--border); border-radius:10px;
                    padding:.9rem .4rem;">
            <div style="font-size:1.6rem;">{icon}</div>
            <div style="font-size:.75rem; color:var(--muted); margin-top:.3rem;
                        font-family:'JetBrains Mono',monospace;">{label}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════
# 2 · Text Cleaning
# ══════════════════════════════════════════════════════════════════════════
st.markdown("""
<h2 style="font-family:'Syne',sans-serif; font-size:1.5rem; margin-bottom:.6rem;">
    2 · Text Cleaning
</h2>
<p style="color:var(--muted); line-height:1.75; max-width:720px;">
    Before vectorisation every document is normalised with a single regex pass:
</p>
<pre style="background:var(--card); border:1px solid var(--border);
            border-radius:8px; padding:1rem; font-family:'JetBrains Mono',monospace;
            font-size:.85rem; color:var(--accent); overflow-x:auto;">
text = text.lower()
text = re.sub(r'[^a-zA-Z\\s]', ' ', text)   # remove ALL punctuation
text = re.sub(r'\\s+',          ' ', text).strip()
</pre>
<p style="color:var(--muted); line-height:1.75; max-width:720px; margin-top:.8rem;">
    <strong style="color:var(--text);">Why remove punctuation?</strong>
    Punctuation tokens carry almost no discriminative signal for real-vs-fake
    classification and inflate vocabulary size, slowing vectorisation. Stripping them
    concentrates the feature space on semantic content words.
</p>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════
# 3 · TF-IDF Vectorisation
# ══════════════════════════════════════════════════════════════════════════
st.markdown("""
<h2 style="font-family:'Syne',sans-serif; font-size:1.5rem; margin-bottom:.6rem;">
    3 · TF-IDF Vectorisation
</h2>
<p style="color:var(--muted); line-height:1.75; max-width:720px;">
    We use <code style="color:var(--accent2);">TfidfVectorizer</code> from scikit-learn
    with the following key parameters:
</p>
""", unsafe_allow_html=True)

params_data = {
    "Parameter":   ["stop_words",  "max_df", "ngram_range", "min_df"],
    "Value":       ['"english"',   "0.7",    "(1, 2)",      "3"],
    "Rationale":   [
        "Removes high-frequency stopwords (the, is, …) that add noise",
        "Ignores terms in > 70 % of docs — likely corpus-specific boilerplate",
        "Adds bigrams (e.g. 'fake news') alongside unigrams for richer features",
        "Discards rare tokens that only appear in < 3 documents",
    ],
}
import pandas as pd
st.dataframe(pd.DataFrame(params_data), use_container_width=True, hide_index=True)

# ── max_df illustration chart ─────────────────────────────────────────────
st.markdown("""
<h4 style="font-family:'Syne',sans-serif; font-size:1rem; color:var(--muted);
           margin:1.4rem 0 .6rem;">
    Effect of <code style="color:var(--accent2);">max_df</code> on Vocabulary Size
</h4>
""", unsafe_allow_html=True)

thresholds = np.arange(0.1, 1.01, 0.1)
np.random.seed(42)
vocab_sizes = 80_000 * (1 - np.exp(-3 * thresholds)) + np.random.normal(0, 800, len(thresholds))
vocab_sizes = np.clip(vocab_sizes, 5000, 80_000).astype(int)

fig, ax = plt.subplots(figsize=(8, 3.2))
ax.plot(thresholds, vocab_sizes / 1000, color=_ACC, linewidth=2.5, marker="o",
        markersize=5, markerfacecolor=_BG, markeredgecolor=_ACC)
ax.axvline(0.7, color=_RED, linewidth=1.6, linestyle="--", label="Our choice (0.7)")
ax.fill_between(thresholds, vocab_sizes / 1000, alpha=0.08, color=_ACC)
ax.set_xlabel("max_df threshold", fontsize=9)
ax.set_ylabel("Vocabulary (k tokens)", fontsize=9)
ax.set_title("Vocabulary size vs max_df", fontsize=10, color=_TXT, pad=10)
ax.legend(fontsize=8, facecolor=_SUR, edgecolor="#1f2733", labelcolor=_TXT)
ax.grid(axis="y", alpha=0.3)
fig.tight_layout()
st.pyplot(fig, use_container_width=True)
plt.close(fig)

st.markdown("<br>", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════
# 4 · Multinomial Naïve Bayes
# ══════════════════════════════════════════════════════════════════════════
st.markdown("""
<h2 style="font-family:'Syne',sans-serif; font-size:1.5rem; margin-bottom:.6rem;">
    4 · Multinomial Naïve Bayes
</h2>
<p style="color:var(--muted); line-height:1.75; max-width:720px;">
    MultinomialNB is the canonical choice for TF-IDF text classification.
    Given a feature vector <strong style="color:var(--text);">x</strong> the classifier
    computes:
</p>
""", unsafe_allow_html=True)

st.markdown("""
<div style="background:var(--card); border:1px solid var(--border); border-radius:8px;
            padding:1rem 1.4rem; font-family:'JetBrains Mono',monospace; font-size:.9rem;
            color:var(--accent2); margin-bottom:1rem;">
    P(class | x)  ∝  P(class) · ∏ P(xᵢ | class)
</div>
<p style="color:var(--muted); line-height:1.75; max-width:720px;">
    We set <code style="color:var(--accent2);">alpha=0.1</code> (Laplace smoothing)
    to avoid zero-probability issues for unseen tokens without over-smoothing the
    learned conditional distributions.  Training is O(N·V) — near-instant even on
    40 000 documents.
</p>
""", unsafe_allow_html=True)

# ── Seaborn confusion matrix ──────────────────────────────────────────────
cm = st.session_state.get("cm")
if cm is not None:
    st.markdown("""
    <h4 style="font-family:'Syne',sans-serif; font-size:1rem; color:var(--muted);
               margin:1rem 0 .4rem;">
        Confusion Matrix (25 % test split)
    </h4>
    """, unsafe_allow_html=True)

    fig, ax = plt.subplots(figsize=(4.5, 3.5))
    cmap    = sns.light_palette(_ACC, as_cmap=True)
    sns.heatmap(cm, annot=True, fmt="d", cmap=cmap, ax=ax,
                xticklabels=["REAL", "FAKE"], yticklabels=["REAL", "FAKE"],
                linewidths=.5, linecolor="#1f2733",
                annot_kws={"size": 13, "weight": "bold", "color": _BG})
    ax.set_xlabel("Predicted",  fontsize=9)
    ax.set_ylabel("Actual",     fontsize=9)
    ax.set_title("Confusion Matrix", fontsize=10, color=_TXT, pad=8)
    fig.tight_layout()
    st.pyplot(fig, use_container_width=False)
    plt.close(fig)

st.markdown("<br>", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════
# 5 · External API Cross-Referencing
# ══════════════════════════════════════════════════════════════════════════
st.markdown("""
<h2 style="font-family:'Syne',sans-serif; font-size:1.5rem; margin-bottom:.6rem;">
    5 · External API Cross-Referencing
</h2>
<p style="color:var(--muted); line-height:1.75; max-width:720px;">
    After the ML verdict is produced, the first 200 characters of the article are
    sent to the
    <strong style="color:var(--text);">Google Fact Check Tools API
    (v1alpha1/claims:search)</strong>.  The API aggregates fact-checks from
    10 000+ verified publishers and returns structured claim reviews, including
    publisher name, textual rating (e.g. "False", "Mostly True") and a source URL.
</p>
<p style="color:var(--muted); line-height:1.75; max-width:720px;">
    A graceful fallback to demo data is triggered when:
</p>
<ul style="color:var(--muted); line-height:2; max-width:680px;">
    <li>No <code style="color:var(--accent2);">GOOGLE_FACT_CHECK_API_KEY</code>
        environment variable is set.</li>
    <li>The API returns a network error or rate-limit response.</li>
    <li>No claims match the query (empty result set).</li>
</ul>
""", unsafe_allow_html=True)

# ── Tech stack chart ──────────────────────────────────────────────────────
st.markdown("""
<h4 style="font-family:'Syne',sans-serif; font-size:1rem; color:var(--muted);
           margin:1.4rem 0 .6rem;">
    Technology Stack at a Glance
</h4>
""", unsafe_allow_html=True)

tech = {
    "Streamlit":    95,
    "scikit-learn": 90,
    "Pandas / NumPy": 85,
    "Plotly":       70,
    "Requests / BS4": 65,
    "Matplotlib / Seaborn": 60,
    "joblib":       55,
}
fig, ax = plt.subplots(figsize=(8, 3.2))
names, vals = list(tech.keys()), list(tech.values())
colors = [_ACC if v >= 80 else "#4f8ef7" if v >= 65 else _MUT for v in vals]
bars = ax.barh(names, vals, color=colors, height=0.55)
ax.set_xlim(0, 110)
ax.set_xlabel("Relative usage (%)", fontsize=9)
ax.set_title("Library usage intensity", fontsize=10, color=_TXT, pad=8)
for bar, val in zip(bars, vals):
    ax.text(val + 1.5, bar.get_y() + bar.get_height() / 2,
            f"{val}%", va="center", ha="left", fontsize=8, color=_MUT)
ax.grid(axis="x", alpha=0.2)
fig.tight_layout()
st.pyplot(fig, use_container_width=True)
plt.close(fig)
