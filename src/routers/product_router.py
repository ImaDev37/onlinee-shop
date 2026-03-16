from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from src.database import SessionLocal
from src.models.product import Product
from src.schemas.product_schema import ProductCreate


router = APIRouter(prefix="/products")


async def get_db():
    async with SessionLocal() as session:
        yield session


@router.post("/")
async def create_product(product: ProductCreate, db: AsyncSession = Depends(get_db)):
    new_product = Product(
        name=product.name,
        price=product.price
    )

    db.add(new_product)
    await db.commit()

    return {"message": "Товар успешно создан"}


@router.get("/")
async def get_products(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Product))
    products = result.scalars().all()

    return products