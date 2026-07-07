from pydantic import BaseModel


class MenuItemCreate(BaseModel):
    name: str
    description: str
    price: float
    category_id: str


class MenuItemUpdate(BaseModel):
    name: str
    description: str
    price: float
    category_id: str


class MenuItemResponse(BaseModel):
    id: str
    name: str
    description: str
    price: float
    category_id: str