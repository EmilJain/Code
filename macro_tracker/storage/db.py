from __future__ import annotations

from sqlalchemy import JSON, Date, Float, Integer, String, Text, TIMESTAMP
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class CountrySignal(Base):
    __tablename__ = "country_signals"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    timestamp: Mapped[str] = mapped_column(TIMESTAMP(timezone=True), nullable=False)
    country_code: Mapped[str] = mapped_column(String(3), nullable=False)
    asset_class: Mapped[str] = mapped_column(String(20), nullable=False)
    signal_name: Mapped[str] = mapped_column(String(50), nullable=False)
    signal_value: Mapped[float | None] = mapped_column(Float)
    signal_label: Mapped[str | None] = mapped_column(String(20))
    composite_score: Mapped[float | None] = mapped_column(Float)
    raw_data: Mapped[dict | None] = mapped_column(JSON)


class NewsArticle(Base):
    __tablename__ = "news_articles"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    fetched_at: Mapped[str] = mapped_column(TIMESTAMP(timezone=True), nullable=False)
    country_code: Mapped[str | None] = mapped_column(String(3))
    asset_class: Mapped[str | None] = mapped_column(String(20))
    headline: Mapped[str] = mapped_column(Text, nullable=False)
    url: Mapped[str | None] = mapped_column(Text)
    source: Mapped[str | None] = mapped_column(String(100))
    sentiment: Mapped[str | None] = mapped_column(String(20))
    sentiment_confidence: Mapped[float | None] = mapped_column(Float)
    topics: Mapped[list | None] = mapped_column(JSON)
    summary: Mapped[str | None] = mapped_column(Text)


class CommoditySignalRow(Base):
    __tablename__ = "commodity_signals"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    timestamp: Mapped[str] = mapped_column(TIMESTAMP(timezone=True), nullable=False)
    commodity_name: Mapped[str] = mapped_column(String(50), nullable=False)
    category: Mapped[str] = mapped_column(String(20), nullable=False)
    price: Mapped[float] = mapped_column(Float)
    change_1d_pct: Mapped[float | None] = mapped_column(Float)
    change_1w_pct: Mapped[float | None] = mapped_column(Float)
    rsi_14: Mapped[float | None] = mapped_column(Float)
    trend: Mapped[str | None] = mapped_column(String(20))
    sentiment: Mapped[str | None] = mapped_column(String(20))
    composite_score: Mapped[float | None] = mapped_column(Float)


class MacroRelease(Base):
    __tablename__ = "macro_releases"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    release_date: Mapped[str] = mapped_column(Date, nullable=False)
    country_code: Mapped[str] = mapped_column(String(3), nullable=False)
    indicator: Mapped[str] = mapped_column(String(50), nullable=False)
    actual_value: Mapped[float | None] = mapped_column(Float)
    previous_value: Mapped[float | None] = mapped_column(Float)
    consensus_value: Mapped[float | None] = mapped_column(Float)
    surprise_pct: Mapped[float | None] = mapped_column(Float)
    unit: Mapped[str | None] = mapped_column(String(30))
