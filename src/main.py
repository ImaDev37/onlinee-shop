from fastapi import FastAPI
import uvicorn

from src.database import engine, Base
from src.routers.user_router import router as user_router
from src.routers.product_router import router as product_router
from src.routers.order_router import router as order_router


app = FastAPI()

app.include_router(user_router)
app.include_router(product_router)
app.include_router(order_router)

@app.get("/")
async def root():
    return {"status": "Online shop"}


@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


if __name__ == "__main__":
    uvicorn.run("src.main:app", reload=True)