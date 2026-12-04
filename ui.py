import streamlit as st
from auth import logout, go_auth

PALETTE = ["#1B5E20", "#2E7D32", "#43A047", "#81C784", "#C8E6C9"]


def inject_css():
    st.markdown(
        """
<style>
[data-testid="stSidebar"], [data-testid="collapsedControl"],
[data-testid="stSidebarCollapsedControl"], header[data-testid="stHeader"],
footer {display: none !important;}
.block-container {padding: 1rem 3rem 3rem 3rem; max-width: 100% !important;}

.logo {font-size: 1.6rem; font-weight: 800; color: #1B5E20; letter-spacing: -0.5px;}
.logo span {color: #43A047;}
.logo small {display:block; font-size:.7rem; font-weight:500; color:#6b7c6b; letter-spacing:0;}

.hero {
    background: linear-gradient(135deg, #1B5E20 0%, #2E7D32 50%, #66BB6A 100%);
    color: white; padding: 48px 40px; border-radius: 22px; margin: 10px 0 26px 0;
    box-shadow: 0 10px 30px rgba(46,125,50,.25);
}
.hero h1 {font-size: 2.6rem; font-weight: 800; margin: 0 0 8px 0; color: white;}
.hero p {font-size: 1.1rem; opacity: .92; margin: 0; max-width: 640px;}

.auth-side {
    background: linear-gradient(135deg, #1B5E20 0%, #2E7D32 55%, #66BB6A 100%);
    color: white; padding: 48px 40px; border-radius: 22px; min-height: 480px;
    box-shadow: 0 10px 30px rgba(46,125,50,.25);
}
.auth-side h1 {font-size: 2.4rem; font-weight: 800; color: white; margin: 0 0 10px 0;}
.auth-side p {font-size: 1.1rem; opacity: .92;}
.auth-side ul {list-style: none; padding: 0; margin-top: 28px; font-size: 1.05rem; line-height: 2.2;}

.kpi {
    background: white; border-radius: 16px; padding: 20px 22px;
    border: 1px solid #E3EEE3; border-left: 6px solid #43A047;
    box-shadow: 0 4px 14px rgba(0,0,0,.05);
}
.kpi .lbl {font-size: .85rem; color: #6b7c6b; font-weight: 600;}
.kpi .val {font-size: 2rem; font-weight: 800; color: #1B2A1B; line-height: 1.2;}
.kpi .sub {font-size: .8rem; color: #2E7D32;}

.step {
    background: #F1F8E9; border-radius: 16px; padding: 22px; height: 100%;
    border: 1px solid #DCEDC8;
}
.step .num {font-size: 1.8rem;}
.step b {font-size: 1.05rem; color: #1B5E20;}
.step p {margin: 6px 0 0 0; font-size: .9rem; color: #46594a;}

.chip {display:inline-block; padding: 5px 14px; border-radius: 999px; color: white;
       font-weight: 600; font-size: .85rem; margin-right: 8px;}

.section-title {font-size: 1.5rem; font-weight: 800; color: #1B2A1B; margin: 28px 0 12px 0;}
hr.nav-line {border: none; border-top: 1px solid #E3EEE3; margin: 4px 0 8px 0;}
</style>
""",
        unsafe_allow_html=True,
    )


def hero(title, subtitle):
    st.markdown(
        f'<div class="hero"><h1>{title}</h1><p>{subtitle}</p></div>',
        unsafe_allow_html=True,
    )


def kpi(label, value, sub=""):
    return (
        f'<div class="kpi"><div class="lbl">{label}</div>'
        f'<div class="val">{value}</div><div class="sub">{sub}</div></div>'
    )


LOGO = (
    '<div class="logo">♻️ Waste<span>AI</span>'
    "<small>Smart Waste Analyzer</small></div>"
)


def navbar(pages, user=None):
    weights = [2.4] + [1.15] * len(pages) + [1.1, 1.1]
    cols = st.columns(weights, vertical_alignment="center")

    cols[0].markdown(LOGO, unsafe_allow_html=True)
    for col, page in zip(cols[1:1 + len(pages)], pages):
        col.page_link(page)

    a, b = cols[-2], cols[-1]
    if user:
        a.caption(f"👤 {user['name'].split()[0]}")
        b.button("Logout", on_click=logout, use_container_width=True, key="nav_logout")
    else:
        if a.button("Login", use_container_width=True, key="nav_login"):
            go_auth("Login")
        if b.button("Sign up", type="primary", use_container_width=True, key="nav_signup"):
            go_auth("Sign up")

    st.markdown('<hr class="nav-line">', unsafe_allow_html=True)