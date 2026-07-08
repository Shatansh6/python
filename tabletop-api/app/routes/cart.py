from fastapi import APIRouter, Depends

from app.auth.dependencies import get_current_user
from app.controllers.cart_controller import (
    add_to_cart,
    get_cart,
    remove_from_cart
)
from app.schemas.cart import CartCreate

router = APIRouter(
    prefix="/cart",
    tags=["Cart"]
)


@router.post("/add")
async def add(
    cart: CartCreate,
    current_user=Depends(get_current_user)
):
    return await add_to_cart(cart, current_user)


@router.get("/")
async def get(
    current_user=Depends(get_current_user)
):
    return await get_cart(current_user)


@router.delete("/{cart_id}")
async def delete(
    cart_id: str,
    current_user=Depends(get_current_user)
):
    return await remove_from_cart(
        cart_id,
        current_user
    )