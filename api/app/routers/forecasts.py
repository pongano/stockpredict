from fastapi import APIRouter

from app.schemas.forecasts import ForecastPoint, ForecastResponse
from app.services.forecast_service import build_sample_forecast

router = APIRouter(tags=["forecasts"])


@router.get("/forecasts/{symbol}", response_model=ForecastResponse)
def get_forecast(symbol: str, horizon_days: int = 7) -> ForecastResponse:
    points: list[ForecastPoint] = build_sample_forecast(
        symbol=symbol.upper(),
        horizon_days=horizon_days,
    )
    return ForecastResponse(
        symbol=symbol.upper(),
        horizon_days=horizon_days,
        model_name="baseline-moving-average",
        points=points,
        disclaimer="Forecast output is for informational use only, not investment advice.",
    )
