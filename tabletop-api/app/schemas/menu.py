from pydantic import BaseModel


class MenuItemCreate(BaseModel):
    name: str
    price: float
    category: str


class MenuItemUpdate(BaseModel):
    name: str
    price: float
    category: str