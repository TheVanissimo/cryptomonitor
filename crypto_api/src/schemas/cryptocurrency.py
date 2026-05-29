from pydantic import BaseModel


class Cryptocurrency(BaseModel):
    id: int
    symbol: str
    name: str
