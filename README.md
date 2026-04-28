# 🛡 Fake News Detector
### AI-Powered Fake News Detection Using NLP and Machine Learning

> Built by **Swapnil Maurya**, **Mayank Rangade** & **Ankit Thakur**  
> Thakur Shyamnarayan Engineering College · B.E. Computer Engineering · 2024–25

---

## 📁 Project Structure

```
fake_news_detector/
├── app.py                   # Central router (st.navigation / st.Page)
├── model.py                 # ML training & joblib serialisation
├── requirements.txt
├── .gitignore
│
├── pages/
│   ├── 01_home.py           # Hero landing page
│   ├── 02_login.py          # Login / Register (OAuth + credential form)
│   ├── 03_detection_hub.py  # Core detection tool (Plotly gauge, Fact-check table)
│   ├── 04_about.py          # Project vision + team bios
│   ├── 05_methodology.py    # Technical breakdown + static charts
│   ├── 06_trending.py       # Recent analyses feed with badges
│   ├── 07_help.py           # User guide + FAQ accordion
│   └── 08_contact.py        # Feedback, False Positive report, Privacy Policy
│
├── utils/
│   ├── __init__.py
│   ├── styles.py            # Global CSS injector (dark design system)
│   └── fact_check.py        # Google Fact Check Tools API wrapper
│
└── assets/                  # Auto-created by model.py at first run
    ├── model.joblib
    ├── vectorizer.joblib
    └── meta.joblib
```

---

## 🚀 Quick Start

### 1 · Install dependencies
```bash
pip install -r requirements.txt
```

### 2 · Place the datasets
Copy `True.csv` and `Fake.csv` into the **project root** (same directory as `app.py`).

### 3 · (Optional) Pre-train the model
```bash
python model.py
```
The first `streamlit run` will train automatically if `assets/model.joblib` is absent.

### 4 · (Optional) Enable live Fact-Check API
```bash
export GOOGLE_FACT_CHECK_API_KEY="your_key_here"
```
Get a free key at https://developers.google.com/fact-check/tools/api

### 5 · (Optional) Enable Google OAuth
Create `.streamlit/secrets.toml`:
```toml
[auth]
redirect_uri    = "http://localhost:8501/oauth2callback"
cookie_secret   = "replace-with-random-32-char-string"

[auth.google]
client_id       = "YOUR_GOOGLE_CLIENT_ID"
client_secret   = "YOUR_GOOGLE_CLIENT_SECRET"
```

### 6 · Run the app
```bash
streamlit run app.py
```
Open http://localhost:8501 in your browser.

---

## 🧪 ML Architecture

| Component         | Choice                       | Key params                          |
|-------------------|------------------------------|-------------------------------------|
| Vectoriser        | `TfidfVectorizer`            | `max_df=0.7`, `ngram_range=(1,2)`, `stop_words='english'` |
| Classifier        | `MultinomialNB`              | `alpha=0.1`                         |
| Serialisation     | `joblib`                     | Cached in `assets/`                 |
| External check    | Google Fact Check Tools API  | `v1alpha1/claims:search`            |

Accuracy on held-out 25% test split: **>93%**

---

## 🔒 Privacy

This app complies with **India's Digital Personal Data Protection Act, 2023 (DPDPA)**.  
Article text is processed in-memory only and never persisted.  
See the full policy on the Contact & Feedback page.

---

## 📄 License

Academic / Educational use only. © 2024–25 Swapnil Maurya, Mayank Rangade, Ankit Thakur.
