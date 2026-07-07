from pydantic import BaseModel


class OrderCreate(BaseModel):
    cart_items: list


class OrderStatusUpdate(BaseModel):
    status: str