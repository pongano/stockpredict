from datetime import date, timedelta

from app.schemas.forecasts import ForecastPoint


def build_sample_forecast(symbol: str, horizon_days: int) -> list[ForecastPoint]:
    """Return placeholder forecast points until the ML pipeline is connected."""
    del symbol

    base_price = 100.0
    return [
        ForecastPoint(
            date=date.today() + timedelta(days=offset),
            predicted_close=round(base_price + (offset * 0.75), 2),
        )
        for offset in range(1, horizon_days + 1)
    ]
