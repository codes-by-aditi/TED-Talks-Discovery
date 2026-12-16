"""Talkscape - TED Talks Discovery Platform. Developed by Aditi Chaudhary."""
import streamlit as st
from core import ui

st.set_page_config(page_title="Talkscape · TED Talks Discovery", page_icon="🎙️", layout="wide")
ui.inject()

pages = [
    st.Page("views/home.py", title="Discover", default=True),
    st.Page("views/explore.py", title="Explore"),
    st.Page("views/studio.py", title="Recommendation Studio"),
    st.Page("views/insights.py", title="Insights"),
    st.Page("views/about.py", title="About"),
    st.Page("views/privacy.py", title="Privacy"),
]

st.navigation(pages, position="top").run()
st.markdown('<div class="foot">Talkscape · Developed by Aditi Chaudhary · Talk data © TED, used for educational purposes</div>', unsafe_allow_html=True)
