from fastapi import APIRouter, Depends

from app.auth.dependencies import get_current_user

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)


@router.post("/")
async def place_order(
    current_user=Depends(get_current_user)
):
    pass


@router.get("/")
async def get_orders(
    current_user=Depends(get_current_user)
):
    pass


@router.get("/{order_id}")
async def get_order(
    order_id: str,
    current_user=Depends(get_current_user)
):
    pass


@router.patch("/{order_id}/cancel")
async def cancel_order(
    order_id: str,
    current_user=Depends(get_current_user)
):
    pass