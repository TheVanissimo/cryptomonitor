from fastapi import APIRouter, status, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models.user import UserDB
from schemas.user import UserCreate
from db import get_db

users_router = APIRouter(prefix="/users", tags=["Users"])


@users_router.post(
    path="",
    status_code=status.HTTP_201_CREATED,
    summary="Создать пользователя",
)
async def create_user(data: UserCreate, db: AsyncSession = Depends(get_db)):
    user = UserDB(
        username=data.username,
        email=data.email,
        password_hash=data.password,  # пока без хеширования
    )
    db.add(user)
    await db.commit()
    return {"id": user.id}


@users_router.get(
    path="",
    status_code=status.HTTP_200_OK,
    summary="Получить пользователей",
)
async def get_users(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(UserDB))
    return result.scalars().all()
