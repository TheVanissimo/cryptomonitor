from pydantic import BaseModel


class PortfolioCreate(BaseModel):
    user_id: int
    crypto_id: int
    amount: float
    avg_purchase_price: float


class Portfolio(BaseModel):
    id: int
    user_id: int
    crypto_id: int
    amount: float
    avg_purchase_price: float
