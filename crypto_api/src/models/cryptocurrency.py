from sqlalchemy import Column, Integer, String

from db import Base


class CryptocurrencyDB(Base):
    __tablename__ = "cryptocurrencies"

    id = Column(Integer, primary_key=True, index=True)
    symbol = Column(String, nullable=False, unique=True)  # BTC
    name = Column(String, nullable=False)
