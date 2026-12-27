# Talkscape – TED Talks Discovery Platform

**Talkscape** is a content-based TED Talks discovery and recommendation platform built using Python and Streamlit. It allows users to explore 4,005 TED Talks, discover similar talks, and analyze insights through interactive visualizations.

**Developed by Aditi Chaudhary** | Infosys Springboard Internship Project

## Live Demo

[Explore Talkscape](https://ted-talks-discovery-9jznbcb7mdf52eiek7ufbx.streamlit.app/)

## Features

- **Discover:** Explore popular, trending, and latest TED Talks.
- **Explore:** Search and filter talks by title, speaker, topic, views, duration, and language.
- **Recommendations:** Discover similar talks using three methods: Combined Text, Transcript, and Topics.
- **Insights:** Analyze TED Talks data through interactive charts and evaluation metrics.
- **About & Privacy:** Learn about the platform and its data practices.

## Technology Stack

- **Language:** Python
- **Frontend:** Streamlit
- **Data Processing:** Pandas, NumPy
- **NLP:** TF-IDF Vectorization
- **Recommendation:** Cosine Similarity
- **Visualization:** Plotly
- **Model Storage:** Joblib, NumPy

## Recommendation Methodology

The platform uses TF-IDF vectorization and cosine similarity to identify similar TED Talks.

Three recommendation approaches are implemented:
1. **Combined Text:** Uses titles, descriptions, and transcripts.
2. **Transcript:** Uses talk transcripts.
3. **Topics:** Uses topic-based information.

Precomputed similarity results make recommendations faster and more efficient.

## Project Structure

```text
Aditi-TED-Talks-Discovery/
│
├── app.py
├── app/
├── views/
├── core/
├── scripts/
├── data/
├── models/
├── notebooks/
├── requirements.txt
└── README.md
```

## Run Locally

```bash
git clone https://github.com/codes-by-aditi/TED-Talks-Discovery.git

cd TED-Talks-Discovery

python -m venv .venv

.venv\Scripts\activate

pip install -r requirements.txt

streamlit run app.py
```

## Evaluation

The recommendation system is evaluated using an 80/20 train-test split, with TED's related-talk links as relevance labels.

Evaluation results include recommendation quality metrics and are available on the Insights page.

## Future Improvements

- Personalized recommendations
- Improved relevance evaluation
- Hybrid recommendation techniques
- User-based recommendation history

---

**Project:** Talkscape – TED Talks Discovery Platform

**Developer:** Aditi Chaudhary

**Live Application:** https://ted-talks-discovery-9jznbcb7mdf52eiek7ufbx.streamlit.app/

**GitHub Repository:** https://github.com/codes-by-aditi/TED-Talks-Discovery
<img width="5436" height="4560" alt="codes-by-aditi-ted-talks-discovery-diagram" src="https://github.com/user-attachments/assets/d9d52d9c-5746-4e72-a449-b9e86af8c11b" />

