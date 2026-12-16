"""Cached data + recommendation access. Everything is loaded from precomputed artefacts (no heavy work per click)."""
import json
from pathlib import Path
import numpy as np, pandas as pd, streamlit as st

ROOT = Path(__file__).resolve().parent.parent
METHODS = {"combined": "Combined text", "transcript": "Transcript", "topics": "Topics"}
METHOD_HELP = {
    "combined": "TF-IDF over title, description, transcript, speaker bio and topic tags together.",
    "transcript": "TF-IDF over the full spoken transcript only: finds talks that use similar language.",
    "topics": "TF-IDF over TED's topic tags only: finds talks filed under similar themes.",
}

@st.cache_data(show_spinner="Loading TED Talks...")
def load_talks() -> pd.DataFrame:
    df = pd.read_csv(ROOT / "data" / "ted_talks_app.csv")
    df["topics"] = df["topic_list"].fillna("").map(lambda s: [t for t in s.split("|") if t])
    df["speaker"] = df["speaker_1"].fillna("Unknown speaker")
    df["minutes"] = (df["duration"] / 60).round(1)
    df["description"] = df["description"].fillna("")
    df["published_date"] = pd.to_datetime(df["published_date"], errors="coerce")
    return df

@st.cache_resource(show_spinner=False)
def load_index():
    z = np.load(ROOT / "models" / "neighbors.npz")
    kw = {int(k): v for k, v in json.load(open(ROOT / "models" / "keywords.json")).items()}
    return {m: (z["idx"][i], z["score"][i]) for i, m in enumerate(z["methods"])}, kw

@st.cache_data
def load_eval():
    p = ROOT / "models" / "evaluation.json"
    return json.load(open(p)) if p.exists() else None

def recommend(row_idx: int, method: str, k: int = 6) -> pd.DataFrame:
    """Top-k most similar talks from the precomputed cosine-similarity neighbours of the chosen TF-IDF method."""
    df = load_talks(); nb, kw = load_index(); idx, sc = nb[method]
    src = df.iloc[row_idx]; out = df.iloc[idx[row_idx][:k]].copy()
    out["similarity"] = sc[row_idx][:k]
    out = out[out["similarity"] > 0]
    out["why"] = [why(src, r, kw) for r in out.itertuples()]
    return out

def why(src, r, kw) -> str:
    topics = [t for t in r.topics if t in src["topics"]][:4]
    words = [w for w in kw.get(int(r.talk_id), [])[:30] if w in set(kw.get(int(src["talk_id"]), [])[:30])][:4]
    bits = []
    if topics: bits.append("shared topics: " + ", ".join(topics))
    if words: bits.append("shared key terms: " + ", ".join(words))
    return "; ".join(bits) or "similar overall wording in the TF-IDF space"
