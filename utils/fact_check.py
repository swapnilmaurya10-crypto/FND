"""utils/fact_check.py – Google Fact Check Tools API (v1alpha1) wrapper."""

import os
import requests
from typing import List, Dict, Any

FACT_CHECK_API = "https://factchecktools.googleapis.com/v1alpha1/claims:search"
_API_KEY = os.environ.get("GOOGLE_FACT_CHECK_API_KEY", "")


def query_fact_check_api(query: str, max_results: int = 5) -> List[Dict[str, Any]]:
    """
    Query the Google Fact Check Tools API for claims matching `query`.
    Returns a list of structured claim dicts.
    """
    if not _API_KEY:
        return _mock_fact_check(query)

    params = {
        "query":        query[:200],
        "key":          _API_KEY,
        "pageSize":     max_results,
        "languageCode": "en",
    }

    try:
        r = requests.get(FACT_CHECK_API, params=params, timeout=6)
        r.raise_for_status()
        data = r.json()
        return _parse_claims(data.get("claims", []))
    except Exception:
        return _mock_fact_check(query)


# ── parsers ────────────────────────────────────────────────────────────────
def _parse_claims(raw_claims: list) -> List[Dict[str, Any]]:
    out = []
    for c in raw_claims:
        for review in c.get("claimReview", []):
            out.append({
                "claim":     c.get("text", "—"),
                "claimant":  c.get("claimant", "Unknown"),
                "publisher": review.get("publisher", {}).get("name", "—"),
                "rating":    review.get("textualRating", "—"),
                "url":       review.get("url", "#"),
            })
    return out


# ── mock fallback (no API key) ─────────────────────────────────────────────
def _mock_fact_check(query: str) -> List[Dict[str, Any]]:
    """
    Returns placeholder rows so the UI always has something to show when no
    API key is configured or during development.
    """
    q = query[:60].strip(".")
    return [
        {
            "claim":     f"Claim related to: '{q}'",
            "claimant":  "Various Sources",
            "publisher": "⚠ Live API key not set – showing demo data",
            "rating":    "Unverified",
            "url":       "#",
        },
        {
            "claim":     "Set GOOGLE_FACT_CHECK_API_KEY env var to enable real results",
            "claimant":  "System",
            "publisher": "Fake News Detector",
            "rating":    "Configuration Note",
            "url":       "https://developers.google.com/fact-check/tools/api/reference/rest",
        },
    ]
