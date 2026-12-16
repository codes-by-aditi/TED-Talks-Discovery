import streamlit as st
from core import ui
from core.data import load_talks

df = load_talks()
st.markdown('<div class="hero"><div class="kicker">Talkscape</div><h1>Find the talk that <em>changes</em><br>how you think.</h1>'
            f'<p>Search {len(df):,} TED Talks, or pick one you loved and let TF-IDF similarity surface what to watch next.</p></div>', unsafe_allow_html=True)

with st.form("home_search", border=False):
    c1, c2 = st.columns([5, 1])
    q = c1.text_input("Search", placeholder="Try “creativity”, “climate”, or a speaker name…", label_visibility="collapsed")
    go = c2.form_submit_button("Search", type="primary", width="stretch")
if go:
    st.session_state["explore_q"] = q
    st.switch_page("views/explore.py")

st.markdown('<div class="kicker">Popular topics</div>', unsafe_allow_html=True)
top = df.explode("topics")["topics"].value_counts().head(12)
for c, (t, n) in zip(st.columns(6) + st.columns(6), top.items()):
    if c.button(f"{t} · {n}", key=f"t_{t}", width="stretch"):
        st.session_state["explore_topics"] = [t]; st.switch_page("views/explore.py")

st.markdown("### Most-watched talks")
ui.grid(df.nlargest(6, "views"))
st.markdown("### Newest in the collection")
ui.grid(df.sort_values("published_date", ascending=False).head(3))
st.markdown("### Where to next?")
c1, c2, c3 = st.columns(3)
c1.page_link("views/studio.py", label="Get recommendations from a talk you love", icon="🎯")
c2.page_link("views/insights.py", label="See what the dataset says", icon="📊")
c3.page_link("views/about.py", label="How it works", icon="📖")
