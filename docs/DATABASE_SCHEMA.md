# Initial Database Schema

## `symbols`

- `id`
- `symbol`
- `name`
- `exchange`
- `is_active`
- `created_at`
- `updated_at`

## `prices`

- `id`
- `symbol_id`
- `trade_date`
- `open`
- `high`
- `low`
- `close`
- `adjusted_close`
- `volume`
- `created_at`

## `forecasts`

- `id`
- `symbol_id`
- `model_name`
- `forecast_date`
- `target_date`
- `predicted_close`
- `created_at`

## `model_runs`

- `id`
- `model_name`
- `symbol_id`
- `run_type`
- `horizon_days`
- `mae`
- `rmse`
- `mape`
- `artifact_path`
- `created_at`
