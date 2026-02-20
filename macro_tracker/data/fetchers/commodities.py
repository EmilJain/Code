from __future__ import annotations

import yfinance as yf


class CommodityFetcher:
    def get_commodity_signals(self, ticker: str) -> dict:
        data = yf.download(ticker, period="6mo", interval="1d", auto_adjust=False, progress=False)
        close = data["Close"].dropna()
        high = data["High"].dropna()
        low = data["Low"].dropna()

        sma20 = close.rolling(20).mean().iloc[-1]
        sma50 = close.rolling(50).mean().iloc[-1]

        delta = close.diff()
        gain = delta.clip(lower=0).rolling(14).mean()
        loss = (-delta.clip(upper=0)).rolling(14).mean().replace(0, 1e-9)
        rsi = 100 - (100 / (1 + (gain / loss)))

        tr = (high - low).combine((high - close.shift()).abs(), max).combine((low - close.shift()).abs(), max)
        atr14 = tr.rolling(14).mean().iloc[-1]
        atr_3m_avg = tr.rolling(60).mean().iloc[-1]

        return {
            "ticker": ticker,
            "price": float(close.iloc[-1]),
            "change_1d_pct": float((close.iloc[-1] / close.iloc[-2] - 1) * 100),
            "change_1w_pct": float((close.iloc[-1] / close.iloc[-6] - 1) * 100),
            "above_sma20": bool(close.iloc[-1] > sma20),
            "above_sma50": bool(close.iloc[-1] > sma50),
            "rsi_14": float(rsi.iloc[-1]),
            "atr_14": float(atr14),
            "volatility_regime": "high" if atr14 > atr_3m_avg else "normal",
        }
