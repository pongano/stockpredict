from src.models.baseline import run_baseline_forecast


def main() -> None:
    result = run_baseline_forecast(symbol="AAPL", last_close=192.35, horizon_days=7)
    print("Training scaffold ready")
    print(
        f"symbol={result.symbol} last_close={result.last_close} "
        f"horizon_days={result.forecast_horizon_days}"
    )


if __name__ == "__main__":
    main()
