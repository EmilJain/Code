from datetime import datetime
from pydantic import BaseModel, Field


class SignalSnapshot(BaseModel):
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    country_code: str
    asset_class: str
    signal_name: str
    signal_value: float | None = None
    signal_label: str | None = None
    composite_score: float | None = None
    raw_data: dict = Field(default_factory=dict)
