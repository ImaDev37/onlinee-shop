from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.database import SessionLocal
from src.models.order import Order
from src.schemas.order_schema import OrderCreate


router = APIRouter(prefix="/orders")


async def get_db():
    async with SessionLocal() as session:
        yield session


@router.post("/")
async def create_order(order: OrderCreate, db: AsyncSession = Depends(get_db)):
    new_order = Order(
        user_id=order.user_id
    )

    db.add(new_order)
    await db.commit()

    return {"message": "Заказ успешно создан"}