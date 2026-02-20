from __future__ import annotations

import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    fred_api_key: str = os.getenv("FRED_API_KEY", "")
    newsapi_key: str = os.getenv("NEWSAPI_KEY", "")
    alpha_vantage_key: str = os.getenv("ALPHA_VANTAGE_KEY", "")
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    postgres_url: str = os.getenv("POSTGRES_URL", "postgresql://localhost/macro_tracker")
    redis_url: str = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    market_data_ttl_seconds: int = 15 * 60
    news_ttl_seconds: int = 30 * 60


settings = Settings()
