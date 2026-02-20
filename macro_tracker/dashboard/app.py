from __future__ import annotations

import pandas as pd
import streamlit as st

from dashboard.components.country_card import render_country_card
from dashboard.components.heatmap import render_heatmap
from dashboard.components.news_feed import render_news_feed


st.set_page_config(layout="wide", page_title="Macro Signal Tracker")


def render_country_heatmap() -> None:
    st.title("🌍 Country Overview")
    sample = pd.DataFrame(
        [
            {"country": "US", "bonds": 0.5, "fx": 0.7, "equities": 0.8},
            {"country": "EU", "bonds": -0.2, "fx": 0.1, "equities": 0.0},
            {"country": "JP", "bonds": 0.3, "fx": -0.5, "equities": 0.2},
        ]
    )
    render_heatmap(sample)


def render_country_detail() -> None:
    st.title("📊 Country Detail")
    country = st.selectbox("Select country", ["US", "EU", "JP", "GB", "CN", "CH", "CA", "AU", "HK", "KR"])
    cols = st.columns(3)
    with cols[0]:
        render_country_card(country_name=f"{country} Bonds", score=0.4, label="Bullish")
    with cols[1]:
        render_country_card(country_name=f"{country} FX", score=0.1, label="Neutral")
    with cols[2]:
        render_country_card(country_name=f"{country} Equities", score=-0.2, label="Bearish")

    render_news_feed([
        {"title": f"{country} central bank policy commentary", "sentiment": "neutral"},
        {"title": f"{country} inflation surprises to upside", "sentiment": "negative"},
    ])


def render_commodities() -> None:
    st.title("🛢️ Commodities Dashboard")
    st.info("Commodity cards and sparklines are populated from commodity_signals table.")


def render_history() -> None:
    st.title("📈 Signal History")
    points = pd.DataFrame({"t": pd.date_range("2025-01-01", periods=30), "score": pd.Series(range(30)) / 30})
    st.line_chart(points, x="t", y="score")


pages = {
    "🌍 Country Heatmap": render_country_heatmap,
    "📊 Country Detail": render_country_detail,
    "🛢️ Commodities": render_commodities,
    "📈 Signal History": render_history,
}

selection = st.sidebar.radio("Navigation", list(pages.keys()))
pages[selection]()
