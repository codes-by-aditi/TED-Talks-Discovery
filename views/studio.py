import streamlit as st
from core import ui
from core.data import METHODS, METHOD_HELP, load_talks, recommend

df = load_talks()
st.markdown("# Recommendation Studio")
st.write("Pick a talk you enjoyed. Talkscape ranks every other talk by cosine similarity of TF-IDF vectors.")
labels = (df.title + "  ·  " + df.speaker).tolist()
default = df.index[df.title == "Do schools kill creativity?"]
i = st.selectbox("Choose a talk (type to search)", range(len(df)), format_func=lambda j: labels[j],
                 index=int(default[0]) if len(default) else 0, help="Type part of a title or speaker name.")
c1, c2 = st.columns([3, 1])
method = c1.radio("Recommendation method", list(METHODS), format_func=METHODS.get, horizontal=True)
k = c2.slider("How many", 3, 12, 6)
st.caption(METHOD_HELP[method])
st.markdown('<div class="kicker">You selected</div>', unsafe_allow_html=True)
ui.grid(df.iloc[[i]], cols=1)

tab1, tab2 = st.tabs(["Recommended for you", "Compare all three methods"])
with tab1:
    rec = recommend(i, method, k)
    ui.grid(rec, scores=True) if len(rec) else ui.empty("No similar talks found with this method for this talk. Try another method.")
with tab2:
    cols = st.columns(3)
    for c, mth in zip(cols, METHODS):
        c.markdown(f"**{METHODS[mth]}**")
        for r in recommend(i, mth, 5).itertuples():
            c.markdown(f"- [{r.title}]({r.url}) · {r.similarity*100:.0f}%")
    st.caption("Percentages are cosine similarity between TF-IDF vectors. Scores are comparable within a method, not across methods.")
