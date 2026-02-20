from __future__ import annotations

import numpy as np
import pandas as pd
import yfinance as yf
from fredapi import Fred


class BondFetcher:
    def __init__(self, fred_api_key: str | None = None):
        self.fred = Fred(api_key=fred_api_key) if fred_api_key else None

    def get_yield(self, ticker: str) -> dict:
        data = yf.download(ticker, period="3mo", interval="1d", auto_adjust=False, progress=False)
        close = data["Close"].dropna()
        latest = float(close.iloc[-1])
        ma5 = float(close.rolling(5).mean().iloc[-1])
        ma20 = float(close.rolling(20).mean().iloc[-1])
        std = float(close.std()) if float(close.std()) != 0 else 1.0
        direction = "rising" if latest > ma5 else "falling" if latest < ma5 else "flat"
        momentum = (latest - ma20) / std
        return {
            "ticker": ticker,
            "yield": latest,
            "direction": direction,
            "momentum": round(momentum, 3),
            "change_1d": round(float(close.diff().iloc[-1]), 4),
            "change_1w": round(float(close.diff(5).iloc[-1]), 4),
            "change_1m": round(float(close.diff(20).iloc[-1]), 4),
        }

    def get_yield_curve(self, short_ticker: str, long_ticker: str) -> dict:
        short = self.get_yield(short_ticker)["yield"]
        long = self.get_yield(long_ticker)["yield"]
        spread = long - short
        if spread < 0:
            shape = "inverted"
        elif spread < 0.5:
            shape = "flat"
        else:
            shape = "normal"
        return {"spread_bps": round(spread * 100, 2), "shape": shape}

    def get_policy_rate(self, fred_series_id: str) -> float | None:
        if not self.fred:
            return None
        series = self.fred.get_series(fred_series_id)
        if series is None or len(series) == 0:
            return None
        return float(series.dropna().iloc[-1])
