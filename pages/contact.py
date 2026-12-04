import streamlit as st
from ui import hero

hero("Contact us ✉️", "Koi sawaal, suggestion ya collaboration? Humein message bhejo.")

left, right = st.columns([3, 2])

with left:
    with st.form("contact_form", clear_on_submit=True):
        name = st.text_input("Name")
        email = st.text_input("Email")
        msg = st.text_area("Message", height=150)
        sent = st.form_submit_button("Send message", type="primary")
    if sent:
        if name and email and msg:
            st.success("Thanks! Message mil gaya, hum jaldi reply karenge. ✅")
        else:
            st.warning("Saari fields bhar do.")

with right:
    st.markdown("### Get in touch")
    st.markdown("📧 **Email:** yourteam@email.com")
    st.markdown("📍 **Location:** Pune, Maharashtra")
    st.markdown("👥 **Team:** apne team members ke naam yahan likho")