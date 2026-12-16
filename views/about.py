import streamlit as st
from core.data import load_talks
df = load_talks()
st.markdown("# About Talkscape")
st.write(f"Talkscape is a content-based TED Talks discovery platform. It indexes **{len(df):,} talks** and recommends similar talks by comparing "
         "the text of talks, with no user accounts or watch history required.")
st.markdown("### Why recommendation systems?")
st.write("With thousands of talks, search alone only helps if you already know what to look for. Recommenders turn one talk you liked into a path to the next.")
st.markdown("### The machine-learning pipeline")
st.markdown("""
1. **Data cleaning & EDA** – the TED Talks dataset was cleaned and explored in notebooks (`notebooks/`).
2. **Text preparation** – lowercase, strip links/HTML/extra spaces; combine title (×2), description, transcript, speaker bio and topics (×2).
3. **TF-IDF vectorisation** – up to 50,000 uni- and bi-gram features, `min_df=2`, `max_df=0.95`, English stop words, sublinear TF. Topics use `min_df=1`.
4. **Cosine similarity** – every talk is compared with every other; the top 30 neighbours per method are stored in `models/neighbors.npz`.
5. **Serving** – the app loads those files once (cached) and answers each click by lookup, so it stays fast.
6. **Evaluation** – Precision, Recall, NDCG, MAP and hit rate at K = 5 and 10 against TED's related-talk links.
""")
st.markdown("### Three recommendation methods")
st.markdown("- **Combined text:** all text fields together.\n- **Transcript:** the spoken words only.\n- **Topics:** TED's topic tags only.")
st.markdown("### What it does *not* do")
st.write("It is content-based only. Collaborative filtering was considered but not built, because the dataset has no individual user–talk interactions (views are aggregate counts).")
st.markdown("### Technology")
st.write("Python · Pandas · NumPy · Scikit-learn · Plotly · Streamlit")
st.markdown("### Developer")
st.write("**Developed by Aditi Chaudhary** as part of an Infosys Springboard internship project.")
