from pydantic import BaseModel


class CartCreate(BaseModel):
    menu_item_id: str
    quantity: int