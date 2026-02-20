from __future__ import annotations

from collections import Counter


def aggregate_sentiment(sentiments: list[str]) -> dict:
    if not sentiments:
        return {"dominant": "neutral", "counts": {}}
    counts = Counter(sentiments)
    dominant = counts.most_common(1)[0][0]
    return {"dominant": dominant, "counts": dict(counts)}
