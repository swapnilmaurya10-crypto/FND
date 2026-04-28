"""pages/07_help.py – Help & Resources, FAQ, misinformation tips."""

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
        SUPPORT
    </div>
    <h1 style="font-family:'Syne',sans-serif; font-size:2.8rem; font-weight:800;
               color:var(--text); margin:0 0 .5rem;">
        Help &amp; Resources
    </h1>
    <p style="color:var(--muted); max-width:560px; line-height:1.75;">
        Everything you need to get the most out of the Fake News Detector —
        from quick-start guides to media literacy tips.
    </p>
</div>
""", unsafe_allow_html=True)
st.markdown("---")

# ── Quick-start guide ─────────────────────────────────────────────────────
st.markdown("""
<h2 style="font-family:'Syne',sans-serif; font-size:1.5rem; margin-bottom:1rem;">
    📖 User Guide
</h2>
""", unsafe_allow_html=True)

steps = [
    ("1", "Open the Detection Hub", "Click 'Detection Hub' in the sidebar navigation."),
    ("2", "Paste article text", "Copy the full article body into the text area, "
          "or paste a URL in the URL field if you want us to fetch the article automatically."),
    ("3", "Click 'Analyse Now'", "The system will clean the text, run TF-IDF + Naive Bayes, "
          "then cross-reference the Google Fact Check API."),
    ("4", "Read the Gauge", "The Plotly gauge shows AI confidence (0–100%). Higher is more certain. "
          "Green = likely Real; Red = likely Fake."),
    ("5", "Review the Fact-Check Table", "Scroll down for publisher-sourced claim reviews. "
          "Each row shows a matched claim, its publisher, and their rating."),
    ("6", "Check Recent Analyses", "Every query is logged in the 'Recent Analyses' page "
          "for quick comparison across multiple articles."),
]

for num, title, body in steps:
    st.markdown(f"""
    <div class="ncard" style="display:flex; gap:1.2rem; align-items:flex-start;
         padding:1rem 1.3rem;">
        <div style="flex-shrink:0; width:32px; height:32px; border-radius:50%;
                    background:rgba(0,212,170,.15); border:1px solid var(--accent);
                    display:flex; align-items:center; justify-content:center;
                    font-family:'Syne',sans-serif; font-weight:800;
                    color:var(--accent); font-size:.9rem;">
            {num}
        </div>
        <div>
            <strong style="color:var(--text); font-family:'Syne',sans-serif;">{title}</strong>
            <p style="color:var(--muted); font-size:.89rem; margin:.2rem 0 0;
                      line-height:1.6;">{body}</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("---")

# ── Misinformation tips ───────────────────────────────────────────────────
st.markdown("""
<h2 style="font-family:'Syne',sans-serif; font-size:1.5rem; margin-bottom:1rem;">
    🧠 Spotting Misinformation: 7 Rules
</h2>
""", unsafe_allow_html=True)

tips = [
    ("🔍", "Check the source", "Is the outlet well-known? Look for an About page, editorial policy, and contact details."),
    ("📅", "Check the date",   "Old stories often resurface out of context. Verify the publication date before sharing."),
    ("✍️", "Read beyond the headline", "Headlines are written to provoke clicks. The body often tells a different story."),
    ("🖼", "Reverse-image search", "Use Google Images or TinEye to verify whether a photo is being used out of context."),
    ("📚", "Check multiple sources", "If only one outlet is reporting a dramatic story, be sceptical."),
    ("😤", "Notice emotional triggers", "If a headline makes you feel outrage or joy, pause — emotional manipulation is a hallmark of misinformation."),
    ("🤖", "Use tools like this one", "AI-assisted fact-checking is a useful second opinion — but always apply your own critical thinking."),
]

t1, t2 = st.columns(2, gap="large")
for i, (icon, title, body) in enumerate(tips):
    col = t1 if i % 2 == 0 else t2
    with col:
        st.markdown(f"""
        <div class="ncard" style="padding:.9rem 1.2rem; margin-bottom:.6rem;">
            <span style="font-size:1.3rem; margin-right:.5rem;">{icon}</span>
            <strong style="color:var(--text); font-family:'Syne',sans-serif;">{title}</strong>
            <p style="color:var(--muted); font-size:.87rem; margin:.3rem 0 0;
                      line-height:1.6;">{body}</p>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("---")

# ── FAQ accordion ─────────────────────────────────────────────────────────
st.markdown("""
<h2 style="font-family:'Syne',sans-serif; font-size:1.5rem; margin-bottom:1.2rem;">
    ❓ Frequently Asked Questions
</h2>
""", unsafe_allow_html=True)

faqs = [
    ("How accurate is the detection?",
     "Our Multinomial Naïve Bayes model achieves **>93% accuracy** on the 25% held-out test split "
     "of the 40 000-article dataset (Reuters Real + PolitiFact Fake). That said, the model was "
     "trained on English-language political/news content and may underperform on other domains."),

    ("Do you store the articles I submit?",
     "No. Article text is processed in-memory and discarded after the session ends. "
     "We do not log or persist any user-submitted content to disk or a database. "
     "See our full privacy policy on the Contact page."),

    ("What is the Google Fact Check API and why might it show demo data?",
     "The [Google Fact Check Tools API](https://developers.google.com/fact-check/tools/api/reference/rest) "
     "aggregates reviews from 10 000+ verified publishers. To enable live results you need to "
     "set a `GOOGLE_FACT_CHECK_API_KEY` environment variable. "
     "Without it the app shows illustrative placeholder rows."),

    ("Why is the model faster than deep-learning alternatives?",
     "Multinomial Naïve Bayes with TF-IDF is a linear classifier — inference is a single "
     "matrix–vector multiply. No GPU required. Typical prediction latency on this app is **< 50 ms**."),

    ("Can I use this for non-English articles?",
     "Currently no. The model was trained exclusively on English-language data and the "
     "TF-IDF vectoriser uses an English stop-word list. Multilingual support is on the "
     "project roadmap."),

    ("How do I report a wrong prediction?",
     "Head to the **Contact & Feedback** page and use the 'Report a False Positive' form. "
     "Your submission is saved for active-learning retraining in future model versions."),

    ("Is the source code available?",
     "Yes — the project is intended to be open-sourced via GitHub after the academic "
     "evaluation period. Watch the Contact page for the repository link."),
]

for question, answer in faqs:
    with st.expander(f"**{question}**"):
        st.markdown(f'<p style="color:var(--muted); line-height:1.75;">{answer}</p>',
                    unsafe_allow_html=True)

# ── Quick links ───────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("---")
st.markdown("""
<h3 style="font-family:'Syne',sans-serif; font-size:1.1rem; color:var(--muted);
           margin-bottom:1rem;">
    🔗 External Resources
</h3>
""", unsafe_allow_html=True)

links = [
    ("Google Fact Check Explorer",       "https://toolbox.google.com/factcheck/explorer"),
    ("IFCN — Poynter",                   "https://ifcncodeofprinciples.poynter.org/"),
    ("Full Fact (UK)",                   "https://fullfact.org/"),
    ("Boom Live (India)",                "https://www.boomlive.in/"),
    ("Alt News (India)",                 "https://www.altnews.in/"),
    ("scikit-learn Docs",                "https://scikit-learn.org/stable/"),
    ("Streamlit Docs",                   "https://docs.streamlit.io/"),
]

link_html = " &nbsp;·&nbsp; ".join(
    f'<a href="{url}" target="_blank" style="color:var(--accent2);">{name}</a>'
    for name, url in links
)
st.markdown(f'<p style="line-height:2.2; font-size:.9rem;">{link_html}</p>',
            unsafe_allow_html=True)
