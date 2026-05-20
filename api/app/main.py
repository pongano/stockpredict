from fastapi import FastAPI

from app.config import settings
from app.routers import forecasts, health, symbols

app = FastAPI(title=settings.app_name, version=settings.app_version)

app.include_router(health.router)
app.include_router(symbols.router, prefix="/api")
app.include_router(forecasts.router, prefix="/api")
