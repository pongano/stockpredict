from pydantic import BaseModel


class Settings(BaseModel):
    app_name: str = "StockForecast API"
    app_version: str = "0.1.0"
    market_data_provider: str = "yahoo"


settings = Settings()
