# Architecture Overview

## Services

- `web`: renders dashboard, symbol search, charts, and forecast views
- `api`: exposes stock data and forecast endpoints to the frontend
- `ml`: trains models, evaluates them, and produces forecast artifacts

## High-Level Flow

1. `ml` prepares or updates forecast outputs
2. `api` serves symbols, historical prices, metrics, and forecasts
3. `web` consumes API responses and renders them for end users

## Initial Integration Contract

- `GET /health`
- `GET /api/symbols`
- `GET /api/forecasts/{symbol}?horizon_days=7`

## Near-Term Additions

- historical prices endpoint
- backtest metrics endpoint
- database persistence for symbols, prices, and forecasts
- background ingestion and retraining jobs
