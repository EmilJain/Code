from datetime import datetime
from pydantic import BaseModel, Field


class CommoditySignal(BaseModel):
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    commodity_name: str
    category: str
    price: float
    change_1d_pct: float
    change_1w_pct: float
    rsi_14: float
    trend: str
    sentiment: str = "neutral"
    composite_score: float = 0.0
