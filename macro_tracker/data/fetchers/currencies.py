from __future__ import annotations

import yfinance as yf


class CurrencyFetcher:
    def get_fx_signals(self, pair: str) -> dict:
        data = yf.download(pair, period="1y", interval="1d", auto_adjust=False, progress=False)
        close = data["Close"].dropna()

        delta = close.diff()
        gain = delta.clip(lower=0).rolling(14).mean()
        loss = (-delta.clip(upper=0)).rolling(14).mean().replace(0, 1e-9)
        rs = gain / loss
        rsi = 100 - (100 / (1 + rs))

        sma20 = close.rolling(20).mean()
        sma50 = close.rolling(50).mean()

        trend = "bullish" if rsi.iloc[-1] > 55 else "bearish" if rsi.iloc[-1] < 45 else "neutral"

        return {
            "pair": pair,
            "spot": float(close.iloc[-1]),
            "change_1d_pct": float(((close.iloc[-1] / close.iloc[-2]) - 1) * 100),
            "change_1w_pct": float(((close.iloc[-1] / close.iloc[-6]) - 1) * 100),
            "change_1m_pct": float(((close.iloc[-1] / close.iloc[-21]) - 1) * 100),
            "rsi_14": float(rsi.iloc[-1]),
            "above_sma20": bool(close.iloc[-1] > sma20.iloc[-1]),
            "above_sma50": bool(close.iloc[-1] > sma50.iloc[-1]),
            "trend": trend,
            "carry_positive": False,
        }
