from __future__ import annotations

import streamlit as st


def render_news_feed(articles: list[dict]) -> None:
    st.subheader("Latest News")
    for article in articles[:10]:
        sentiment = article.get("sentiment", "neutral")
        st.markdown(f"- **{article.get('title', 'Untitled')}** ({sentiment})")
