from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.database import SessionLocal
from src.models.user import User
from src.schemas.user_schema import UserCreate


router = APIRouter(prefix="/users")


async def get_db():
    async with SessionLocal() as session:
        yield session


@router.post("/register")
async def register_user(user: UserCreate, db: AsyncSession = Depends(get_db)):
    new_user = User(
        phone=user.phone,
        password=user.password
    )

    db.add(new_user)
    await db.commit()

    return {"message": "Пользователь успешно зарегистрирован"}