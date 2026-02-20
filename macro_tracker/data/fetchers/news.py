from __future__ import annotations

from typing import Any

from newsapi import NewsApiClient
from transformers import pipeline


class NewsFetcher:
    def __init__(self, api_key: str):
        self.client = NewsApiClient(api_key=api_key)

    def fetch(self, query: str, language: str = "en", page_size: int = 20) -> list[dict[str, Any]]:
        result = self.client.get_everything(q=query, language=language, sort_by="publishedAt", page_size=page_size)
        return result.get("articles", [])


class NewsSentimentAnalyzer:
    def __init__(self):
        self.pipe = pipeline("text-classification", model="ProsusAI/finbert", return_all_scores=True, device=-1)

    def score(self, text: str) -> dict[str, Any]:
        scores = {entry["label"].lower(): entry["score"] for entry in self.pipe(text[:512])[0]}
        dominant = max(scores, key=scores.get)
        return {"dominant_sentiment": dominant, "confidence": scores[dominant], "scores": scores}
