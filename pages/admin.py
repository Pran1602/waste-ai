from contextlib import closing

import pandas as pd
import streamlit as st

from auth import current_user, get_db, is_admin
from ui import hero, kpi

if not is_admin(current_user()):
    st.error("Ye page sirf admin ke liye hai.")
    st.stop()

hero("Users & Activity 🛡️", "Kaun-kaun signup hua aur kisne kab login kiya.")

with closing(get_db()) as con:
    users = pd.read_sql(
        "SELECT name, username, email, provider, created, last_login FROM users ORDER BY id DESC", con
    )
    logs = pd.read_sql(
        "SELECT ts, name, email, method FROM login_log ORDER BY id DESC LIMIT 200", con
    )

today = pd.Timestamp.now().strftime("%Y-%m-%d")
c1, c2, c3 = st.columns(3)
c1.markdown(kpi("Total Users", len(users)), unsafe_allow_html=True)
c2.markdown(kpi("Google Users", int((users.provider == "google").sum())), unsafe_allow_html=True)
c3.markdown(kpi("Logins Today", int(logs.ts.astype(str).str.startswith(today).sum())), unsafe_allow_html=True)

st.write("")
t1, t2 = st.tabs(["👥 Users", "🕒 Login history"])
with t1:
    st.dataframe(users, use_container_width=True, hide_index=True)
with t2:
    st.dataframe(logs, use_container_width=True, hide_index=True)