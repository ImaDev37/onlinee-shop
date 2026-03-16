from pydantic import BaseModel


class OrderCreate(BaseModel):
    user_id: int


class OrderItemCreate(BaseModel):
    order_id: int
    product_id: int
    quantity: int