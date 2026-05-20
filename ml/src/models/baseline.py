from dataclasses import dataclass


@dataclass
class BaselineForecastResult:
    symbol: str
    last_close: float
    forecast_horizon_days: int


def run_baseline_forecast(symbol: str, last_close: float, horizon_days: int) -> BaselineForecastResult:
    return BaselineForecastResult(
        symbol=symbol.upper(),
        last_close=last_close,
        forecast_horizon_days=horizon_days,
    )
