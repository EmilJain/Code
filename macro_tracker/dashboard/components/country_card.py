from __future__ import annotations

import streamlit as st


def render_country_card(country_name: str, score: float, label: str) -> None:
    color = "🟢" if label.lower() == "bullish" else "🔴" if label.lower() == "bearish" else "⚪"
    st.metric(label=f"{color} {country_name}", value=f"{score:.2f}", delta=label)
