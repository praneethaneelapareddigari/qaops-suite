from pydantic import BaseModel, Field
from typing import Literal

class EventIn(BaseModel):
    event_id: str = Field(..., min_length=3, max_length=100)
    source: str
    status: Literal["ok", "warn", "error"]
    payload: dict

class MetricOut(BaseModel):
    metric: str
    window_days: int
    value: float
