from __future__ import annotations

from typing import Any

import requests
from fredapi import Fred


class MacroFetcher:
    def __init__(self, fred_api_key: str | None = None):
        self.fred = Fred(api_key=fred_api_key) if fred_api_key else None

    def fetch_fred_series(self, series_id: str) -> dict[str, Any]:
        if not self.fred:
            return {"series": series_id, "value": None, "trend_3m": None}
        series = self.fred.get_series(series_id).dropna()
        latest = float(series.iloc[-1])
        trend_3m = float(latest - series.iloc[-4]) if len(series) > 4 else None
        return {"series": series_id, "value": latest, "trend_3m": trend_3m}

    def fetch_world_bank_indicator(self, country: str, indicator: str) -> dict[str, Any]:
        url = f"https://api.worldbank.org/v2/country/{country}/indicator/{indicator}?format=json&per_page=5"
        response = requests.get(url, timeout=20)
        response.raise_for_status()
        payload = response.json()
        observations = payload[1] if len(payload) > 1 else []
        values = [obs["value"] for obs in observations if obs.get("value") is not None]
        return {
            "country": country,
            "indicator": indicator,
            "latest": values[0] if values else None,
            "previous": values[1] if len(values) > 1 else None,
        }
