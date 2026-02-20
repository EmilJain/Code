from __future__ import annotations

from apscheduler.schedulers.blocking import BlockingScheduler


scheduler = BlockingScheduler()


def fetch_all_bond_yields() -> None:
    print("Fetching bonds...")


def fetch_all_fx_rates() -> None:
    print("Fetching FX...")


def fetch_all_equity_indices() -> None:
    print("Fetching equities...")


def fetch_all_commodities() -> None:
    print("Fetching commodities...")


def fetch_and_score_news_all_countries() -> None:
    print("Fetching country news...")


def fetch_and_score_commodity_news() -> None:
    print("Fetching commodity news...")


def fetch_macro_indicators_all_countries() -> None:
    print("Fetching macro indicators...")


@scheduler.scheduled_job("cron", day_of_week="mon-fri", hour="0-23", minute="*/15")
def update_market_data() -> None:
    fetch_all_bond_yields()
    fetch_all_fx_rates()
    fetch_all_equity_indices()
    fetch_all_commodities()


@scheduler.scheduled_job("interval", minutes=30)
def update_news() -> None:
    fetch_and_score_news_all_countries()
    fetch_and_score_commodity_news()


@scheduler.scheduled_job("cron", hour=6, minute=0)
def update_macro() -> None:
    fetch_macro_indicators_all_countries()


if __name__ == "__main__":
    scheduler.start()
