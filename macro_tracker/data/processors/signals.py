from __future__ import annotations


def label_from_score(score: float) -> str:
    if score > 0.5:
        return "bullish"
    if score < -0.5:
        return "bearish"
    return "neutral"
