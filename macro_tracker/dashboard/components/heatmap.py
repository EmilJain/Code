from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st


ASSET_COLUMNS = ["bonds", "fx", "equities"]


def render_heatmap(scores: pd.DataFrame) -> None:
    fig = px.imshow(
        scores[ASSET_COLUMNS],
        x=ASSET_COLUMNS,
        y=scores["country"],
        color_continuous_scale=["red", "white", "green"],
        zmin=-2,
        zmax=2,
        title="Country Asset-Class Signal Heatmap",
    )
    st.plotly_chart(fig, use_container_width=True)
