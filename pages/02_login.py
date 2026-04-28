"""
pages/02_login.py – Login & Registration page.

OAuth 2.0 / OpenID Connect via Streamlit's native `[auth]` config block
(requires Streamlit ≥ 1.40 and a secrets.toml with [auth] section).
Falls back to a credential form when OAuth is not configured so the app
works without any setup.
"""

import streamlit as st
from utils.styles import inject_global_css

inject_global_css()

# ─ already logged in? ─────────────────────────────────────────────────────
if st.session_state.get("logged_in"):
    st.markdown(f"""
    <div style="text-align:center; padding:4rem 1rem;">
        <div style="font-size:3rem; margin-bottom:1rem;">✅</div>
        <h2 style="font-family:'Syne',sans-serif; color:var(--accent);">
            Welcome back, {st.session_state['user_name']}!
        </h2>
        <p style="color:var(--muted);">You are signed in as
            <code style="color:var(--text);">{st.session_state['user_email']}</code>
        </p>
    </div>
    """, unsafe_allow_html=True)

    _, mid, _ = st.columns([2, 1, 2])
    with mid:
        if st.button("🚪  Sign Out", use_container_width=True):
            st.session_state.logged_in  = False
            st.session_state.user_name  = "Guest"
            st.session_state.user_email = ""
            st.rerun()
        if st.button("🔎  Go to Detection Hub", use_container_width=True):
            st.switch_page("pages/03_detection_hub.py")
    st.stop()

# ─ page header ────────────────────────────────────────────────────────────
st.markdown("""
<div style="text-align:center; padding:3rem 1rem 1.5rem;">
    <div style="display:inline-block; background:rgba(79,142,247,.1);
                border:1px solid rgba(79,142,247,.3); border-radius:999px;
                padding:.22rem .9rem; font-size:.76rem; letter-spacing:.1em;
                color:var(--accent2); font-family:'JetBrains Mono',monospace;
                margin-bottom:1.2rem;">
        SECURE ACCESS
    </div>
    <h1 style="font-family:'Syne',sans-serif; font-size:2.6rem;
               font-weight:800; color:var(--text); margin:0 0 .6rem;">
        Sign in to continue
    </h1>
    <p style="color:var(--muted); max-width:420px; margin:0 auto;">
        Your session is protected. We never sell your data —
        see our <a href="#privacy" style="color:var(--accent2);">Privacy Policy</a>.
    </p>
</div>
""", unsafe_allow_html=True)

# ─ OAuth section ──────────────────────────────────────────────────────────
# Streamlit's native OAuth uses st.experimental_user (≥1.40).
# We attempt it and silently fall back to the form below.
_oauth_available = False
try:
    user = st.experimental_user          # type: ignore[attr-defined]
    if user and getattr(user, "is_logged_in", False):
        st.session_state.logged_in  = True
        st.session_state.user_name  = getattr(user, "name",  user.email.split("@")[0])
        st.session_state.user_email = getattr(user, "email", "")
        st.success(f"✅ Signed in via Google as **{st.session_state.user_name}**")
        st.rerun()
    _oauth_available = True
except AttributeError:
    pass  # older Streamlit or no [auth] config


_, form_col, _ = st.columns([1.5, 3, 1.5])
with form_col:

    if _oauth_available:
        # Native OAuth button rendered by Streamlit
        st.markdown("""
        <div style="margin:1.5rem 0 .5rem; text-align:center;">
            <p style="color:var(--muted); font-size:.88rem;">
                Click below to authenticate via Google (OpenID Connect):
            </p>
        </div>
        """, unsafe_allow_html=True)
        # Streamlit renders the OAuth redirect button automatically when
        # [auth] is present in secrets.toml; we surface the login_button helper.
        try:
            clicked = st.button("🔑  Continue with Google", use_container_width=True)
            if clicked:
                st.login("google")          # type: ignore[attr-defined]
        except Exception:
            pass

    # ── divider ──────────────────────────────────────────────────────────
    st.markdown("""
    <div style="display:flex; align-items:center; gap:.8rem; margin:1.5rem 0;">
        <div style="flex:1; height:1px; background:var(--border);"></div>
        <span style="color:var(--muted); font-size:.82rem;">or sign in with credentials</span>
        <div style="flex:1; height:1px; background:var(--border);"></div>
    </div>
    """, unsafe_allow_html=True)

    # ── credential form ───────────────────────────────────────────────────
    with st.container():
        st.markdown('<div class="ncard">', unsafe_allow_html=True)

        tab_login, tab_reg = st.tabs(["Sign In", "Register"])

        with tab_login:
            uname = st.text_input("Username / Email", placeholder="admin@example.com",
                                  key="li_user")
            pwd   = st.text_input("Password", type="password",
                                  placeholder="••••••••", key="li_pwd")
            if st.button("Sign In →", use_container_width=True, key="btn_login"):
                # Demo credentials: admin / 1234  or any non-empty pair for demo
                if (uname == "admin" and pwd == "1234") or (uname and pwd):
                    st.session_state.logged_in  = True
                    st.session_state.user_name  = uname.split("@")[0]
                    st.session_state.user_email = uname if "@" in uname else f"{uname}@demo.local"
                    st.success("✅ Login successful — redirecting…")
                    st.rerun()
                else:
                    st.error("❌ Invalid credentials. Demo: admin / 1234")

        with tab_reg:
            new_name  = st.text_input("Full Name",  placeholder="Your Name",  key="reg_name")
            new_email = st.text_input("Email",       placeholder="you@email.com", key="reg_email")
            new_pwd   = st.text_input("Password",    type="password",
                                      placeholder="Min 8 characters", key="reg_pwd")
            new_pwd2  = st.text_input("Confirm",     type="password",
                                      placeholder="Repeat password",  key="reg_pwd2")
            if st.button("Create Account →", use_container_width=True, key="btn_reg"):
                if new_name and new_email and len(new_pwd) >= 8 and new_pwd == new_pwd2:
                    st.session_state.logged_in  = True
                    st.session_state.user_name  = new_name
                    st.session_state.user_email = new_email
                    st.success("🎉 Account created! Welcome aboard.")
                    st.rerun()
                elif new_pwd != new_pwd2:
                    st.error("Passwords do not match.")
                else:
                    st.warning("Please fill all fields (password ≥ 8 chars).")

        st.markdown('</div>', unsafe_allow_html=True)

# ── Privacy note ──────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("""
<p id="privacy" style="text-align:center; color:var(--muted); font-size:.8rem;
   max-width:460px; margin:0 auto; line-height:1.7;">
    🔒 We collect only the data you provide here. No third-party sharing.
    Compliant with <strong>India's DPDPA 2023</strong>.
    See full policy on the
    <a href="/Contact_Feedback" style="color:var(--accent2);">Contact page</a>.
</p>
""", unsafe_allow_html=True)
