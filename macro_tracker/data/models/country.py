from pydantic import BaseModel


class BondTicker(BaseModel):
    symbol: str
    maturity: str


class EquityIndex(BaseModel):
    symbol: str
    name: str


class CountryConfig(BaseModel):
    name: str
    code: str
    currency: str
    bond_tickers: list[BondTicker]
    equity_index: EquityIndex
    fx_pair: str
    macro_keywords: list[str]
    fred_series: dict[str, str] | None = None
