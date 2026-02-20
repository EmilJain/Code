from __future__ import annotations

import yfinance as yf


class EquityFetcher:
    def get_index_signals(self, symbol: str) -> dict:
        data = yf.download(symbol, period="1y", interval="1d", auto_adjust=False, progress=False)
        close = data["Close"].dropna()
        sma50 = close.rolling(50).mean()
        sma200 = close.rolling(200).mean()

        delta = close.diff()
        gain = delta.clip(lower=0).rolling(14).mean()
        loss = (-delta.clip(upper=0)).rolling(14).mean().replace(0, 1e-9)
        rs = gain / loss
        rsi = 100 - (100 / (1 + rs))

        roc_20 = (close.iloc[-1] / close.iloc[-21] - 1) * 100
        golden_cross = sma50.iloc[-1] > sma200.iloc[-1]

        return {
            "symbol": symbol,
            "price": float(close.iloc[-1]),
            "change_1d_pct": float((close.iloc[-1] / close.iloc[-2] - 1) * 100),
            "change_52w_pct": float((close.iloc[-1] / close.iloc[0] - 1) * 100),
            "above_sma50": bool(close.iloc[-1] > sma50.iloc[-1]),
            "above_sma200": bool(close.iloc[-1] > sma200.iloc[-1]),
            "rsi_14": float(rsi.iloc[-1]),
            "roc_20": float(roc_20),
            "golden_cross": bool(golden_cross),
        }
