# Global Macro Signal Tracker

This project provides a YAML-driven macro signal tracker for the top 10 most traded countries and key commodities.

## Highlights

- Country configuration in `config/countries.yaml`
- Commodity configuration in `config/commodities.yaml`
- Fetchers for bonds, FX, equities, commodities, macro indicators, and news
- Composite signal scoring in `data/processors/aggregator.py`
- SQLAlchemy ORM schema in `storage/db.py`
- APScheduler jobs in `scheduler.py`
- Streamlit dashboard scaffold in `dashboard/app.py`

## Quick start

```bash
cd macro_tracker
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run dashboard/app.py
```

## Environment

Create a `.env` file:

```env
FRED_API_KEY=your_fred_api_key
NEWSAPI_KEY=your_newsapi_key
ALPHA_VANTAGE_KEY=your_alpha_vantage_key
OPENAI_API_KEY=your_openai_key
POSTGRES_URL=postgresql://user:pass@localhost/macro_tracker
REDIS_URL=redis://localhost:6379
```
