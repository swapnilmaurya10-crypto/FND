"""pages/08_contact.py – Contact, Feedback, False-Positive report, Privacy policy."""

import json
import datetime
import streamlit as st
from utils.styles import inject_global_css

inject_global_css()

st.markdown("""
<div style="padding:2.5rem 0 1rem;">
    <div style="display:inline-block; background:rgba(255,75,110,.1);
                border:1px solid rgba(255,75,110,.3); border-radius:999px;
                padding:.22rem .9rem; font-size:.76rem; letter-spacing:.1em;
                color:var(--danger); font-family:'JetBrains Mono',monospace;
                margin-bottom:1rem;">
        GET IN TOUCH
    </div>
    <h1 style="font-family:'Syne',sans-serif; font-size:2.8rem; font-weight:800;
               color:var(--text); margin:0 0 .5rem;">
        Contact &amp; Feedback
    </h1>
    <p style="color:var(--muted); max-width:540px; line-height:1.75;">
        Report errors, send suggestions, or flag a false positive so we can
        improve the model with active learning.
    </p>
</div>
""", unsafe_allow_html=True)
st.markdown("---")

tab_fb, tab_fp, tab_privacy = st.tabs([
    "💬  General Feedback",
    "🚩  Report False Positive",
    "🔒  Privacy Policy (DPDPA 2023)",
])

# ══════════════════════════════════════════════════════════════════════════
# Tab 1 · General Feedback
# ══════════════════════════════════════════════════════════════════════════
with tab_fb:
    st.markdown("""
    <p style="color:var(--muted); line-height:1.7; margin-bottom:1.4rem;">
        We'd love to hear from you — bug reports, feature requests, or just a note
        to say hello. All submissions are read by the team.
    </p>
    """, unsafe_allow_html=True)

    with st.container():
        name    = st.text_input("Your Name",         placeholder="Swapnil Maurya",       key="fb_name")
        email   = st.text_input("Email Address",     placeholder="you@email.com",         key="fb_email")
        subject = st.selectbox("Subject", [
            "General Feedback",
            "Bug Report",
            "Feature Request",
            "Press / Media",
            "Academic Collaboration",
            "Other",
        ], key="fb_subject")
        message = st.text_area("Message", placeholder="Your message here…",
                               height=160, key="fb_message")

        submitted = st.button("Send Feedback →", key="btn_fb")
        if submitted:
            if name.strip() and email.strip() and message.strip():
                # In production: write to DB / send email.
                entry = {
                    "type": "feedback",
                    "name": name, "email": email,
                    "subject": subject, "message": message,
                    "ts": str(datetime.datetime.utcnow()),
                }
                st.session_state.setdefault("feedback_log", []).append(entry)
                st.success("✅ Thank you! Your message has been received.")
            else:
                st.error("Please fill in Name, Email, and Message.")

# ══════════════════════════════════════════════════════════════════════════
# Tab 2 · Report False Positive
# ══════════════════════════════════════════════════════════════════════════
with tab_fp:
    st.markdown("""
    <p style="color:var(--muted); line-height:1.7; margin-bottom:.6rem;">
        A <strong style="color:var(--text);">False Positive</strong> is when our model
        classifies a <em>real</em> article as <span style="color:var(--danger);">FAKE</span>,
        or a <em>fake</em> article as <span style="color:var(--accent);">REAL</span>.
        Reporting these helps us build a correction dataset for active-learning retraining.
    </p>
    <div class="ncard" style="padding:.8rem 1rem; margin-bottom:1.2rem;
         border-left:3px solid var(--warn);">
        <span style="color:var(--warn); font-size:.85rem;">⚠️ All reported items are
        reviewed by a human before being added to the training corpus.</span>
    </div>
    """, unsafe_allow_html=True)

    fp_text   = st.text_area("Paste the article text that was incorrectly classified",
                              height=150, key="fp_text",
                              placeholder="Paste the full article or headline…")
    fp_model  = st.radio("What did the model say?",
                         ["FAKE (but it's actually Real)", "REAL (but it's actually Fake)"],
                         key="fp_model", horizontal=True)
    fp_correct= st.selectbox("Correct label", ["REAL", "FAKE"], key="fp_correct")
    fp_source = st.text_input("Source URL (optional)",
                               placeholder="https://example.com/original-article",
                               key="fp_source")
    fp_note   = st.text_area("Any additional notes?", height=80, key="fp_note")

    fp_name   = st.text_input("Your Name",  placeholder="Optional", key="fp_name")
    fp_email  = st.text_input("Your Email", placeholder="Optional", key="fp_email")

    if st.button("Submit False Positive Report →", key="btn_fp"):
        if fp_text.strip():
            report = {
                "type":          "false_positive",
                "text_snippet":  fp_text[:300],
                "model_said":    fp_model,
                "correct_label": fp_correct,
                "source_url":    fp_source,
                "notes":         fp_note,
                "reporter_name": fp_name,
                "reporter_email":fp_email,
                "ts":            str(datetime.datetime.utcnow()),
            }
            st.session_state.setdefault("fp_log", []).append(report)
            st.success(
                "🚩 Report received. This sample will be reviewed and, if confirmed, "
                "added to the active-learning queue for the next model retraining cycle."
            )
        else:
            st.error("Please paste the article text before submitting.")

# ══════════════════════════════════════════════════════════════════════════
# Tab 3 · Privacy Policy (DPDPA 2023 compliant)
# ══════════════════════════════════════════════════════════════════════════
with tab_privacy:
    st.markdown("""
    <div style="max-width:760px; color:var(--muted); line-height:1.85; font-size:.93rem;">

    <h2 style="font-family:'Syne',sans-serif; color:var(--text); font-size:1.4rem;
               margin:1.2rem 0 .4rem;">Privacy Policy</h2>
    <p style="font-size:.8rem; color:var(--muted);">
        Last updated: January 2025 &nbsp;·&nbsp;
        Compliant with the <strong style="color:var(--text);">
        Digital Personal Data Protection Act, 2023 (DPDPA)</strong>, India.
    </p>

    <h3 style="color:var(--text); font-family:'Syne',sans-serif;
               font-size:1.05rem; margin:1.4rem 0 .4rem;">
        1. Data Fiduciary
    </h3>
    <p>
        This application ("Fake News Detector") is operated by
        <strong style="color:var(--text);">Swapnil Maurya, Mayank Rangade, and Ankit Thakur</strong>
        ("we", "us"), students at Thakur Shyamnarayan Engineering College, Mumbai, India.
        For privacy inquiries contact:
        <a href="mailto:fakenewsdetector@example.com" style="color:var(--accent2);">
            fakenewsdetector@example.com
        </a>
    </p>

    <h3 style="color:var(--text); font-family:'Syne',sans-serif;
               font-size:1.05rem; margin:1.4rem 0 .4rem;">
        2. Personal Data We Collect
    </h3>
    <ul>
        <li><strong style="color:var(--text);">Account data</strong> — Name and email address
            provided during voluntary registration.</li>
        <li><strong style="color:var(--text);">Feedback submissions</strong> — Content of messages
            sent via the Contact form and False Positive reports.</li>
        <li><strong style="color:var(--text);">Session data</strong> — Article text entered in the
            Detection Hub. This is processed <em>in-memory only</em> and never persisted to disk.</li>
    </ul>
    <p>We do <strong style="color:var(--text);">not</strong> collect payment information,
       government identifiers, or biometric data.</p>

    <h3 style="color:var(--text); font-family:'Syne',sans-serif;
               font-size:1.05rem; margin:1.4rem 0 .4rem;">
        3. Purpose &amp; Legal Basis (DPDPA § 4)
    </h3>
    <p>
        Personal data is processed solely for: (a) operating the authentication system,
        (b) responding to your feedback, and (c) improving the ML model via reported
        corrections. We process data on the basis of your <strong style="color:var(--text);">
        free, specific, informed, and unconditional consent</strong> as required by
        DPDPA § 6.
    </p>

    <h3 style="color:var(--text); font-family:'Syne',sans-serif;
               font-size:1.05rem; margin:1.4rem 0 .4rem;">
        4. Data Sharing
    </h3>
    <p>
        We do not sell, rent, or trade personal data. Article text submitted for analysis
        may be sent to the <strong style="color:var(--text);">Google Fact Check Tools API</strong>
        (truncated to 200 characters) — governed by
        <a href="https://policies.google.com/privacy" target="_blank"
           style="color:var(--accent2);">Google's Privacy Policy</a>.
    </p>

    <h3 style="color:var(--text); font-family:'Syne',sans-serif;
               font-size:1.05rem; margin:1.4rem 0 .4rem;">
        5. Data Principal Rights (DPDPA § 11–13)
    </h3>
    <ul>
        <li>Right to <strong style="color:var(--text);">access</strong> personal data we hold.</li>
        <li>Right to <strong style="color:var(--text);">correction</strong> of inaccurate data.</li>
        <li>Right to <strong style="color:var(--text);">erasure</strong> ("Right to be Forgotten").</li>
        <li>Right to <strong style="color:var(--text);">grievance redressal</strong> within 72 hours.</li>
        <li>Right to <strong style="color:var(--text);">nominate</strong> another person to exercise
            rights on your behalf.</li>
    </ul>
    <p>To exercise any right, email us at the address in § 1.</p>

    <h3 style="color:var(--text); font-family:'Syne',sans-serif;
               font-size:1.05rem; margin:1.4rem 0 .4rem;">
        6. Data Retention
    </h3>
    <p>
        Session-level article text is discarded when the browser tab is closed.
        Feedback form submissions are retained for up to <strong style="color:var(--text);">
        12 months</strong> and then deleted.
    </p>

    <h3 style="color:var(--text); font-family:'Syne',sans-serif;
               font-size:1.05rem; margin:1.4rem 0 .4rem;">
        7. Security
    </h3>
    <p>
        Reasonable technical and organisational measures (HTTPS, in-memory processing,
        no plaintext password storage) are applied in accordance with DPDPA § 8.
        This is an academic project — do not submit sensitive personal information.
    </p>

    <h3 style="color:var(--text); font-family:'Syne',sans-serif;
               font-size:1.05rem; margin:1.4rem 0 .4rem;">
        8. Amendments
    </h3>
    <p>
        This policy may be updated to reflect legislative changes or new features.
        Material changes will be communicated via a notice on this page.
    </p>

    </div>
    """, unsafe_allow_html=True)

# ── Contact details strip ─────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("---")
st.markdown("""
<div style="text-align:center; color:var(--muted); font-size:.88rem;
            line-height:2.2;">
    📍 Thakur Shyamnarayan Engineering College, Thakur Village, Kandivali (E),
    Mumbai – 400 101 &nbsp;·&nbsp; Maharashtra, India<br>
    ✉ <a href="mailto:fakenewsdetector@example.com"
          style="color:var(--accent2);">fakenewsdetector@example.com</a>
    &nbsp;·&nbsp;
    🔗 GitHub: <a href="#" style="color:var(--accent2);">github.com/swapnil-tsec/fake-news-detector</a>
</div>
""", unsafe_allow_html=True)
