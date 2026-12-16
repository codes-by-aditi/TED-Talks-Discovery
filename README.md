# Talkscape · TED Talks Discovery Platform

A content-based TED Talks discovery app: search and filter 4,005 talks, get recommendations from any talk you like, and explore the dataset through interactive charts.
**Developed by Aditi Chaudhary** (Infosys Springboard internship project).

## Features
- **Discover** – hero search, popular topics, most-watched and newest talks
- **Explore** – search title/speaker/topic; filter by topic, duration, views, language; sort
- **Recommendation Studio** – three methods (Combined text, Transcript, Topics) with similarity score and a "why" explanation; side-by-side method comparison
- **Insights** – Plotly charts computed from the dataset, plus the offline evaluation table
- **About** and **Privacy** pages

## Methodology
Text is cleaned (lowercase, strip links/HTML), then vectorised with TF-IDF (50,000 features, 1–2-grams, `min_df=2`, `max_df=0.95`, English stop words, sublinear TF; topics use `min_df=1`). Cosine similarity between all talks gives each talk's top-30 neighbours per method (`models/neighbors.npz`). The app only looks these up, so it is fast. Parameters match `notebooks/TED_Talks_Milestone_2_Complete.ipynb`.

## Evaluation
80/20 split (seed 42), TF-IDF fitted on the 3,204-talk training catalogue only; the 801 held-out talks are queries. Relevance = TED's own `related_talks` links (weak proxy labels). Results are in `models/evaluation.json` and on the Insights page. They measure agreement with TED's links, not user satisfaction.
Note: the original Milestone 3 notebook parsed the comma-split `related_talk_list` column and produced no metrics; `scripts/build_artifacts.py` parses the intact `related_talks` column instead.
The app's recommendations use all 4,005 talks as the catalogue so every talk can be selected.

## Structure
```
app.py            entry point + navigation
views/            home, explore, studio, insights, about, privacy
core/             data.py (cached loading + recommend), ui.py (CSS + cards)
scripts/          build_artifacts.py (rebuild TF-IDF neighbours + evaluation)
data/             ted_talks_app.csv (slim dataset used by the app)
models/           neighbors.npz, keywords.json, evaluation.json
notebooks/        data cleaning, EDA, Milestone 2 and 3 notebooks
```

## Run locally (Windows, VS Code terminal)
```
cd Aditi-TED-Talks-Discovery
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```
If PowerShell blocks activation: `Set-ExecutionPolicy -Scope Process Bypass`.

Rebuild artefacts (optional; needs `data/ted_talks_cleaned.csv`, which is git-ignored because it is 89 MB):
```
pip install -r requirements-dev.txt
python scripts/build_artifacts.py slim
python scripts/build_artifacts.py transcript
python scripts/build_artifacts.py combined
python scripts/build_artifacts.py topics
python scripts/build_artifacts.py merge
```

## Deploy
Push to GitHub, then at https://share.streamlit.io choose **Create app**, repository `Aditi-TED-Talks-Discovery`, branch `main`, main file `app.py`, Deploy.

## Future improvements
Free-text recommendations, human-judged relevance labels, hybrid/collaborative filtering if interaction data becomes available.
