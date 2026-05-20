from fastapi import APIRouter

from app.schemas.symbols import Symbol

router = APIRouter(tags=["symbols"])

SAMPLE_SYMBOLS = [
    Symbol(symbol="AAPL", name="Apple Inc.", exchange="NASDAQ"),
    Symbol(symbol="MSFT", name="Microsoft Corporation", exchange="NASDAQ"),
    Symbol(symbol="TSLA", name="Tesla, Inc.", exchange="NASDAQ"),
]


@router.get("/symbols", response_model=list[Symbol])
def list_symbols() -> list[Symbol]:
    return SAMPLE_SYMBOLS
