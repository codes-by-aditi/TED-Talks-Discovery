import streamlit as st
from core import ui
from core.data import load_talks

df = load_talks()
st.markdown("# Explore TED Talks")
all_topics = sorted(df.explode("topics")["topics"].dropna().unique())
st.session_state.setdefault("explore_topics", [])
c1, c2 = st.columns([3, 2])
q = c1.text_input("Search title, speaker or topic", value=st.session_state.pop("explore_q", ""), placeholder="e.g. “vulnerability”, “Sir Ken Robinson”")
topics = c2.multiselect("Topics", all_topics, key="explore_topics", help="Show talks tagged with ALL selected topics.")
f1, f2, f3, f4 = st.columns(4)
mins = f1.slider("Duration (minutes)", 1, int(df.minutes.max()) + 1, (1, int(df.minutes.max()) + 1))
views_opt = f2.selectbox("Minimum views", ["Any", "500K+", "1M+", "2M+", "5M+", "10M+"])
langs = ["All"] + df.native_lang.value_counts().index.tolist()
lang = f3.selectbox("Spoken language", langs, help="Native language code of the talk (en = English).")
sort = f4.selectbox("Sort by", ["Most viewed", "Newest", "Oldest", "Shortest", "Longest"])

m = df.minutes.between(*mins)
if q.strip():
    s = q.strip().lower()
    m &= (df.title.str.lower().str.contains(s, regex=False) | df.speaker.str.lower().str.contains(s, regex=False)
          | df.topics.map(lambda t: any(s in x for x in t)))
for t in topics: m &= df.topics.map(lambda x, t=t: t in x)
if views_opt != "Any":
    m &= df.views >= {"500K+": 5e5, "1M+": 1e6, "2M+": 2e6, "5M+": 5e6, "10M+": 1e7}[views_opt]
if lang != "All": m &= df.native_lang == lang
res = df[m].sort_values(*{"Most viewed": ("views", False), "Newest": ("published_date", False), "Oldest": ("published_date", True),
                          "Shortest": ("duration", True), "Longest": ("duration", False)}[sort][:1], ascending=({"Oldest": True, "Shortest": True}.get(sort, False)))
st.caption(f"{len(res):,} talks match")
if res.empty:
    ui.empty("No talks match these filters. Try removing a topic or widening the duration range.")
else:
    n = st.session_state.setdefault("explore_n", 12)
    ui.grid(res.head(n))
    if len(res) > n and st.button("Show more talks"):
        st.session_state["explore_n"] = n + 12; st.rerun()
