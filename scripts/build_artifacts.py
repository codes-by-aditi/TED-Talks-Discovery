"""Rebuild TF-IDF artefacts (same parameters/cleaning as the Milestone 2 notebook).
Usage: python scripts/build_artifacts.py slim|combined|transcript|topics|merge
Reads data/ted_talks_cleaned.csv; writes data/ted_talks_app.csv and models/*."""
import ast, json, re, sys
from pathlib import Path
import numpy as np, pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parent.parent
SRC, SLIM, MODELS = ROOT/"data"/"ted_talks_cleaned.csv", ROOT/"data"/"ted_talks_app.csv", ROOT/"models"
K, TOPN_TERMS = 30, 30
P = dict(max_features=50000, ngram_range=(1, 2), min_df=2, max_df=0.95, stop_words="english", sublinear_tf=True, dtype=np.float32)
PT = {**P, "min_df": 1, "max_df": 1.0}
COLS = {"combined": "combined_text", "transcript": "transcript", "topics": "topics"}

def clean(v):
    t = re.sub(r"https?://\S+|www\.\S+", " ", str(v).lower()); t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", t).strip()

def load():
    df = pd.read_csv(SRC).dropna(subset=["talk_id", "title"]).reset_index(drop=True)
    for c in ["title", "description", "transcript", "about_speakers", "topics"]:
        df[c] = df[c].fillna("").astype(str).map(clean)
    def comb(r):
        p = []
        if r.title: p += [r.title, r.title]
        p += [x for x in (r.description, r.transcript, r.about_speakers) if x]
        if r.topics: p += [r.topics, r.topics]
        return " ".join(p)
    df["combined_text"] = df.apply(comb, axis=1)
    return df

def related_ids(v):
    try: obj = ast.literal_eval(str(v)); return {int(k) for k in obj} if isinstance(obj, dict) else set()
    except Exception: return {int(x) for x in re.findall(r"(?:^|[{,]\s*)(\d+)\s*:", str(v))}

def topk(S, k):
    idx = np.argsort(-S, axis=1)[:, :k]
    return idx.astype(np.int16), np.take_along_axis(S, idx, 1).astype(np.float32)

def sim(A, B, chunk=500):
    return np.vstack([(A[s:s+chunk] @ B.T).toarray() for s in range(0, A.shape[0], chunk)])

def metrics(rel, total, k):
    r = np.array(rel[:k], float); h = r.sum()
    dcg = (r / np.log2(np.arange(2, len(r) + 2))).sum()
    idcg = (1 / np.log2(np.arange(2, min(total, k) + 2))).sum()
    ap = (np.cumsum(r) / np.arange(1, len(r) + 1) * r).sum() / min(total, k)
    return h / k, h / total, dcg / idcg, ap, float(h > 0)

def run(method):
    df = load(); col = COLS[method]; params = PT if method == "topics" else P
    vec = TfidfVectorizer(**params); X = vec.fit_transform(df[col]).tocsr()
    S = sim(X, X); np.fill_diagonal(S, -1); idx, sc = topk(S, K)
    np.savez_compressed(MODELS/f"_nb_{method}.npz", idx=idx, score=np.clip(sc, 0, 1))
    if method == "transcript":
        terms = vec.get_feature_names_out(); kw = {}
        for i, tid in enumerate(df.talk_id):
            row = X.getrow(i); o = np.argsort(-row.data)[:TOPN_TERMS]
            kw[int(tid)] = [terms[row.indices[j]] for j in o]
        json.dump(kw, open(MODELS/"keywords.json", "w"))
    # offline evaluation: 80/20 split, vectorizer fitted on training catalogue only (as in the notebooks)
    tr, te = train_test_split(np.arange(len(df)), test_size=0.2, random_state=42, shuffle=True)
    v2 = TfidfVectorizer(**params); Xtr = v2.fit_transform(df[col].iloc[tr]); Xte = v2.transform(df[col].iloc[te])
    St = sim(Xte.tocsr(), Xtr.tocsr()); tr_ids = df.talk_id.to_numpy()[tr]; pos = {t: i for i, t in enumerate(tr_ids)}
    rows = {5: [], 10: []}; n_eval = 0
    for qi, q in enumerate(te):
        rel = {pos[t] for t in related_ids(df.related_talks.iat[q]) if t in pos}
        if not rel: continue
        n_eval += 1; order = np.argsort(-St[qi])[:10]; flags = [int(o in rel) for o in order]
        for k in rows: rows[k].append(metrics(flags, len(rel), k))
    out = {"queries_total": int(len(te)), "queries_evaluable": n_eval, "catalogue": int(len(tr)), "results": {}}
    for k, v in rows.items():
        m = np.mean(v, 0); out["results"][str(k)] = dict(zip(["precision", "recall", "ndcg", "map", "hit_rate"], map(float, m)))
    json.dump(out, open(MODELS/f"_eval_{method}.json", "w")); print(method, out)

def slim():
    df = pd.read_csv(SRC).dropna(subset=["talk_id", "title"]).reset_index(drop=True)
    df["topic_list"] = df["topics"].map(lambda s: "|".join(ast.literal_eval(s)) if isinstance(s, str) and s.startswith("[") else "")
    keep = ["talk_id", "title", "speaker_1", "views", "comments", "duration", "published_date", "published_year", "event",
            "native_lang", "available_lang_count", "topic_list", "description", "url", "transcript_word_count"]
    df[keep].to_csv(SLIM, index=False); print("slim", df.shape, SLIM.stat().st_size // 1024, "KB")

def merge():
    nb = [np.load(MODELS/f"_nb_{m}.npz") for m in COLS]
    np.savez_compressed(MODELS/"neighbors.npz", idx=np.stack([n["idx"] for n in nb]), score=np.stack([n["score"] for n in nb]),
                        methods=np.array(list(COLS)))
    ev = {m: json.load(open(MODELS/f"_eval_{m}.json")) for m in COLS}
    json.dump({"split": "80/20, random_state=42", "labels": "TED related_talks (proxy labels)", "methods": ev}, open(MODELS/"evaluation.json", "w"), indent=1)
    for f in MODELS.glob("_*"): f.unlink()
    print("merged")

if __name__ == "__main__":
    {"slim": slim, "merge": merge}.get(sys.argv[1], lambda: run(sys.argv[1]))()
