"""
model.py  –  Trains MultinomialNB on True.csv / Fake.csv and serialises
             the pipeline artefacts to disk with joblib.
"""

import os
import re
import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report,
)

# ── paths ──────────────────────────────────────────────────────────────────
BASE_DIR   = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "assets", "model.joblib")
VEC_PATH   = os.path.join(BASE_DIR, "assets", "vectorizer.joblib")
META_PATH  = os.path.join(BASE_DIR, "assets", "meta.joblib")


# ── helpers ────────────────────────────────────────────────────────────────
def clean_text(text: str) -> str:
    text = str(text).lower()
    text = re.sub(r"[^a-zA-Z\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


# ── train / load ───────────────────────────────────────────────────────────
def train_model(
    fake_path: str = "Fake.csv",
    real_path: str = "True.csv",
    force_retrain: bool = False,
):
    """
    Returns (model, vectorizer, accuracy, confusion_matrix).
    Loads cached artefacts if they exist; otherwise trains from scratch.
    """
    os.makedirs(os.path.join(BASE_DIR, "assets"), exist_ok=True)

    if not force_retrain and os.path.exists(MODEL_PATH):
        model      = joblib.load(MODEL_PATH)
        vectorizer = joblib.load(VEC_PATH)
        meta       = joblib.load(META_PATH)
        return model, vectorizer, meta["accuracy"], meta["cm"]

    # ── load data ──────────────────────────────────────────────────────────
    fake = pd.read_csv(fake_path)
    real = pd.read_csv(real_path)

    fake["label"] = "FAKE"
    real["label"] = "REAL"

    data = pd.concat([fake, real], ignore_index=True)
    data = data[["text", "label"]].dropna()
    data["text"] = data["text"].apply(clean_text)

    X = data["text"]
    y = data["label"]

    # ── vectorise ──────────────────────────────────────────────────────────
    vectorizer = TfidfVectorizer(
        stop_words="english",
        max_df=0.7,
        ngram_range=(1, 2),
        min_df=3,
    )
    X_vec = vectorizer.fit_transform(X)

    # ── split & train ──────────────────────────────────────────────────────
    X_train, X_test, y_train, y_test = train_test_split(
        X_vec, y, test_size=0.25, random_state=42, stratify=y
    )

    model = MultinomialNB(alpha=0.1)
    model.fit(X_train, y_train)

    y_pred   = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    cm       = confusion_matrix(y_test, y_pred, labels=["REAL", "FAKE"])

    print(classification_report(y_test, y_pred))
    print(f"Accuracy: {accuracy:.4f}")

    # ── persist ────────────────────────────────────────────────────────────
    joblib.dump(model,      MODEL_PATH)
    joblib.dump(vectorizer, VEC_PATH)
    joblib.dump({"accuracy": accuracy, "cm": cm}, META_PATH)

    return model, vectorizer, accuracy, cm


# ── standalone run ─────────────────────────────────────────────────────────
if __name__ == "__main__":
    train_model(force_retrain=True)
