import streamlit as st
from auth import current_user, login, signup

# Pehle se logged in hai to seedha Dashboard
if current_user():
    st.switch_page("pages/dashboard.py")

# Login page ki width pehle jaisi rakho (baaki pages full width)
st.markdown(
    "<style>.block-container{max-width:1250px !important; margin:0 auto;}</style>",
    unsafe_allow_html=True,
)

# Navbar ke Login / Sign up button se aaya mode
pref = st.session_state.pop("_auth_pref", None)
if pref:
    st.session_state["auth_mode"] = pref
if st.session_state.pop("_goto_login", False):
    st.session_state["auth_mode"] = "Login"
st.session_state.setdefault("auth_mode", "Login")

left, right = st.columns([1.1, 1], gap="large")

with left:
    st.markdown(
        """
<div class="auth-side">
  <h1>♻️ Waste AI</h1>
  <p>Kachre ko pehchano, uski value nikalo, aur dekho kahan kitna jama hai.</p>
  <ul>
    <li>📷 YOLO se recyclable detection</li>
    <li>💰 Weight aur scrap value (₹) estimate</li>
    <li>🗺️ Live map: High / Medium / Low</li>
    <li>📈 Model analytics</li>
  </ul>
</div>
""",
        unsafe_allow_html=True,
    )

with right:
    with st.container(border=True):
        mode = st.segmented_control(
            "Mode", ["Login", "Sign up"], key="auth_mode", label_visibility="collapsed"
        ) or "Login"

        if mode == "Login":
            st.subheader("Welcome back 👋")
            if st.session_state.pop("_signup_ok", False):
                st.success("Account ban gaya! Ab login karo. ✅")

            with st.form("login_form"):
                ident = st.text_input("Username ya Email")
                pw = st.text_input("Password", type="password")
                go = st.form_submit_button("Login", type="primary", use_container_width=True)
            if go:
                ok, msg = login(ident, pw)
                if ok:
                    st.switch_page("pages/dashboard.py")
                else:
                    st.error(msg)
        else:
            st.subheader("Create your account")
            with st.form("signup_form"):
                name = st.text_input("Full name")
                username = st.text_input("Username")
                email = st.text_input("Email")
                pw = st.text_input("Password", type="password")
                pw2 = st.text_input("Confirm password", type="password")
                go = st.form_submit_button("Sign up", type="primary", use_container_width=True)
            if go:
                ok, msg = signup(name, username, email, pw, pw2)
                if ok:
                    st.session_state["_signup_ok"] = True
                    st.session_state["_goto_login"] = True
                    st.rerun()
                else:
                    st.error(msg)

        st.markdown(
            "<div style='text-align:center;color:#8a9a8a;margin:6px 0'>— ya —</div>",
            unsafe_allow_html=True,
        )
        if st.button("Continue with Google", use_container_width=True):
            try:
                st.login()
            except Exception:
                st.error("Google login setup nahi hua. `.streamlit/secrets.toml` mein [auth] check kar.")