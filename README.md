# StockForecast

Monorepo scaffold for a stock price forecasting web application. This repository is structured around four areas:

- `web/`: Next.js frontend for dashboards, charts, and forecast views
- `api/`: FastAPI backend for symbols, prices, forecasts, and metrics
- `ml/`: Python ML package for training, inference, and evaluation
- `docs/`: architecture and planning documents

## Getting Started

This scaffold focuses on project structure and starter files. Dependencies are not installed automatically.

### Suggested local setup

1. Copy `.env.example` to `.env` and adjust values as needed.
2. Install frontend dependencies from the repository root with `npm install`.
3. Install backend dependencies in `api/`.
4. Install ML dependencies in `ml/`.
5. Start implementing P0 features from `PROJECT_PLAN.md`.

## Workspace Layout

```text
.
|-- api/
|-- docs/
|-- ml/
|-- web/
|-- .env.example
|-- .editorconfig
|-- .gitattributes
|-- .gitignore
|-- package.json
|-- PROJECT_PLAN.md
`-- README.md
```

## Repository Setup

### Git

This workspace is initialized as a Git repository on the `main` branch.

### Package Manager

The root `package.json` uses `npm` workspaces for the frontend package in `web/`.
Run frontend commands from the repository root when convenient.

## Suggested Commands

### Frontend

```bash
npm install
npm run dev:web
```

### API

```bash
cd api
pip install -e .
uvicorn app.main:app --reload
```

### ML

```bash
cd ml
pip install -e .
python -m src.pipelines.train
```
