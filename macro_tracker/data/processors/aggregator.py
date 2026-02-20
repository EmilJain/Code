from __future__ import annotations


def compute_country_score(
    bond_signals: dict,
    fx_signals: dict,
    equity_signals: dict,
    macro_signals: dict,
    news_signals: dict,
) -> dict:
    scores: dict[str, float | str] = {}

    bond_score = 0.0
    if bond_signals.get("direction") == "falling":
        bond_score += 1
    if bond_signals.get("curve_shape") == "normal":
        bond_score += 0.5
    if bond_signals.get("momentum", 0) < -1:
        bond_score += 1
    scores["bonds"] = max(-2, min(2, bond_score))

    fx_score = 0.0
    if fx_signals.get("above_sma20"):
        fx_score += 1
    if fx_signals.get("rsi_14", 50) > 55:
        fx_score += 0.5
    if fx_signals.get("carry_positive"):
        fx_score += 0.5
    scores["fx"] = max(-2, min(2, fx_score))

    eq_score = 0.0
    if equity_signals.get("above_sma200"):
        eq_score += 1
    if equity_signals.get("rsi_14", 50) > 50:
        eq_score += 0.5
    if equity_signals.get("golden_cross"):
        eq_score += 0.5
    scores["equities"] = max(-2, min(2, eq_score))

    macro_bias = macro_signals.get("bias", 0)
    sentiment_map = {"positive": 0.5, "neutral": 0, "negative": -0.5}
    news_adj = sentiment_map.get(news_signals.get("dominant_sentiment", "neutral"), 0)

    composite = (
        scores["bonds"] * 0.25
        + scores["fx"] * 0.25
        + scores["equities"] * 0.25
        + macro_bias * 0.15
        + (news_adj * 2) * 0.10
    )
    scores["composite"] = round(composite, 2)
    scores["label"] = "Bullish" if composite > 0.5 else "Bearish" if composite < -0.5 else "Neutral"
    return scores
