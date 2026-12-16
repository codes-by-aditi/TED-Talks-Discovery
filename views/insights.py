import pandas as pd, plotly.express as px, streamlit as st
from core.data import METHODS, load_eval, load_talks

df = load_talks()
st.markdown("# Insights & Analytics")
st.caption("Every number below is computed from the dataset in this repository.")
c = st.columns(5)
for col, (v, l) in zip(c, [(f"{len(df):,}", "talks"), (f"{df.speaker.nunique():,}", "speakers"), (f"{df.views.sum()/1e9:.1f}B", "total views"),
                           (f"{df.minutes.median():.0f} min", "median length"), (f"{df.published_year.min()}–{df.published_year.max()}", "published")]):
    col.markdown(f'<div class="stat"><b>{v}</b><span>{l}</span></div>', unsafe_allow_html=True)
PAL = ["#5b3a8c", "#f2a516", "#0e7c72", "#c2410c", "#2b2160"]
def style(f, h=360):
    f.update_layout(height=h, margin=dict(l=0, r=0, t=30, b=0), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_family="DM Sans", showlegend=False)
    st.plotly_chart(f, width="stretch")
a, b = st.columns(2)
with a:
    st.markdown("### Most-watched talks")
    t = df.nlargest(10, "views").iloc[::-1]
    style(px.bar(t, x="views", y="title", orientation="h", color_discrete_sequence=PAL, hover_data=["speaker"], labels={"title": ""}))
with b:
    st.markdown("### Speakers with the most talks")
    t = df.speaker.value_counts().head(10).iloc[::-1].reset_index(); t.columns = ["speaker", "talks"]
    style(px.bar(t, x="talks", y="speaker", orientation="h", color_discrete_sequence=[PAL[2]], labels={"speaker": ""}))
a, b = st.columns(2)
with a:
    st.markdown("### Popular topics")
    t = df.explode("topics")["topics"].value_counts().head(15).iloc[::-1].reset_index(); t.columns = ["topic", "talks"]
    style(px.bar(t, x="talks", y="topic", orientation="h", color_discrete_sequence=[PAL[1]], labels={"topic": ""}))
with b:
    st.markdown("### Talks published per year")
    t = df.published_year.value_counts().sort_index().reset_index(); t.columns = ["year", "talks"]
    style(px.area(t, x="year", y="talks", color_discrete_sequence=[PAL[0]]))
a, b, c3 = st.columns(3)
with a:
    st.markdown("### Views distribution")
    style(px.histogram(df, x="views", nbins=50, log_x=True, color_discrete_sequence=[PAL[0]]), 300)
with b:
    st.markdown("### Duration (minutes)")
    style(px.histogram(df, x="minutes", nbins=40, color_discrete_sequence=[PAL[2]]), 300)
with c3:
    st.markdown("### Spoken language")
    t = df.native_lang.value_counts().head(6).reset_index(); t.columns = ["language", "talks"]
    style(px.bar(t, x="language", y="talks", log_y=True, color_discrete_sequence=[PAL[3]]), 300)
    st.caption("Log scale: English dominates the collection.")

st.markdown("---\n### Recommender evaluation")
ev = load_eval()
if not ev: st.info("Run `python scripts/build_artifacts.py` to generate evaluation results.")
else:
    k = st.radio("Cut-off K", [5, 10], horizontal=True)
    rows = [{"Method": METHODS[m], **{n.replace("_", " ").title(): round(v["results"][str(k)][n], 3) for n in ["precision", "recall", "ndcg", "map", "hit_rate"]}} for m, v in ev["methods"].items()]
    st.dataframe(pd.DataFrame(rows).set_index("Method"), width="stretch")
    q = ev["methods"]["combined"]
    st.caption(f"Offline test: {q['queries_evaluable']} of {q['queries_total']} held-out talks used as queries against a {q['catalogue']}-talk catalogue (80/20 split, seed 42). "
               "Relevance labels are TED's own “related talks” links, which are weak proxies, not human judgements. Scores measure agreement with those links, not user satisfaction.")
