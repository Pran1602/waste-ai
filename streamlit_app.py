import streamlit as st
from auth import current_user, is_admin
from ui import inject_css, navbar

st.set_page_config(
    page_title="Waste AI", page_icon="♻️", layout="wide",
    initial_sidebar_state="collapsed",
)

user = current_user()

dashboard = st.Page("pages/dashboard.py", title="Dashboard", icon="📊", default=True)
detection = st.Page("pages/detection.py", title="Detection", icon="📷")
live_map = st.Page("pages/map.py", title="Live Map", icon="🗺️")
analytics = st.Page("pages/analytics.py", title="Analytics", icon="📈")
contact = st.Page("pages/contact.py", title="Contact", icon="✉️")
login_pg = st.Page("pages/login.py", title="Login", icon="🔐")
admin_pg = st.Page("pages/admin.py", title="Users", icon="🛡️")

menu = [dashboard, detection, live_map, analytics, contact]
if is_admin(user):
    menu.append(admin_pg)

nav = st.navigation(menu + [login_pg], position="hidden")
inject_css()
navbar(menu, user)
nav.run()