from fastapi import APIRouter, status, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from db import get_db
from models.user import UserDB
from schemas.login import LoginData

auth_router = APIRouter(prefix="/auth", tags=["Auth"])


@auth_router.post(
    path="/login",
    status_code=status.HTTP_200_OK,
    summary="Войти в аккаунт",
)
async def login(data: LoginData, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(UserDB).where(UserDB.username == data.username))
    user = result.scalar_one_or_none()

    if not user or user.password_hash != data.password:
        raise HTTPException(status_code=401, detail="Неверный логин или пароль")

    return {
        "id": user.id,
        "username": user.username,
        "email": user.email,
    }
