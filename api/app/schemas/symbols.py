from pydantic import BaseModel


class Symbol(BaseModel):
    symbol: str
    name: str
    exchange: str
