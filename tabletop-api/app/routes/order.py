from fastapi import APIRouter, Depends

from app.auth.dependencies import get_current_user
from app.controllers.order_controller import (
    place_order,
    get_orders,
    get_order
)

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)


@router.post("/")
async def create_order(
    current_user=Depends(get_current_user)
):
    return await place_order(current_user)


@router.get("/")
async def get_all_orders(
    current_user=Depends(get_current_user)
):
    return await get_orders(current_user)


@router.get("/{order_id}")
async def get_single_order(
    order_id: str,
    current_user=Depends(get_current_user)
):
    return await get_order(
        order_id,
        current_user
    )