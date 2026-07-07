from pydantic import BaseModel


class CartItemCreate(BaseModel):
    menu_item_id: str
    quantity: int


class CartItemUpdate(BaseModel):
    quantity: int