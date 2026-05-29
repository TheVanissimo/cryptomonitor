from sqlalchemy import Column, Integer, ForeignKey, Float

from db import Base
from models.cryptocurrency import CryptocurrencyDB  # type: ignore


class PortfolioDB(Base):
    __tablename__ = "portfolio"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    crypto_id = Column(Integer, ForeignKey("cryptocurrencies.id"), nullable=False)

    amount = Column(Float, nullable=False)
    avg_purchase_price = Column(Float, nullable=False)
