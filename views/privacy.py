import streamlit as st
st.markdown("# Privacy")
st.write("Talkscape is a portfolio project. This page describes what the application itself does.")
st.markdown("""
### What data the app uses
The app uses a static, pre-built TED Talks dataset bundled with it (titles, speakers, descriptions, topics, view counts). It contains no personal data about visitors.

### What the app stores about you
Nothing. There are no accounts, no database, no cookies set by the app code and no saved search history. Your search text, filters and selected talks live only in your browser session's memory and disappear when you close or refresh the page.

### Third parties
The app is hosted on Streamlit Community Cloud, and fonts load from Google Fonts. Those services may process technical data such as your IP address under their own privacy policies. Talk links open on ted.com, which has its own policy.

### How the dataset is used
Talk text is converted into TF-IDF vectors and compared mathematically to find similar talks. Nothing you type is sent to any AI service or used to train a model.

### Limitations
Recommendations are based on text similarity only; they may miss talks that are related in ways the wording does not show. The data covers talks published up to 2020 and may not match TED's current catalogue. TED Talks content belongs to TED.
""")
