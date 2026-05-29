from fastapi import APIRouter, status, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models.search_history import SearchHistoryDB
from db import get_db

search_router = APIRouter(prefix="/search", tags=["Search"])


@search_router.get(
    path="/history/{user_id}",
    status_code=status.HTTP_200_OK,
    summary="Получить историю поиска",
)
async def get_history(user_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(SearchHistoryDB).where(SearchHistoryDB.user_id == user_id)
    )
    return result.scalars().all()
