from datetime import date

from pydantic import BaseModel, Field


class ForecastPoint(BaseModel):
    date: date
    predicted_close: float = Field(..., gt=0)


class ForecastResponse(BaseModel):
    symbol: str
    horizon_days: int = Field(..., ge=1, le=30)
    model_name: str
    points: list[ForecastPoint]
    disclaimer: str
