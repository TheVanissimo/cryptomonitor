from fastapi import APIRouter, status, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models.portfolio import PortfolioDB
from schemas.portfolio import PortfolioCreate
from db import get_db

portfolio_router = APIRouter(prefix="/portfolio", tags=["Portfolio"])


@portfolio_router.post(
    path="",
    status_code=status.HTTP_201_CREATED,
    summary="Добавить монету в портфель",
)
async def add_to_portfolio(data: PortfolioCreate, db: AsyncSession = Depends(get_db)):
    record = PortfolioDB(
        user_id=data.user_id,
        crypto_id=data.crypto_id,
        amount=data.amount,
        avg_purchase_price=data.avg_purchase_price,
    )
    db.add(record)
    await db.commit()
    return {"id": record.id}


@portfolio_router.get(
    path="/{user_id}",
    status_code=status.HTTP_200_OK,
    summary="Получить портфель пользователя",
)
async def get_portfolio(user_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(PortfolioDB).where(PortfolioDB.user_id == user_id))
    return result.scalars().all()
