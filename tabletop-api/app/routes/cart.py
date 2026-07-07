from fastapi import APIRouter, Depends

from app.auth.dependencies import get_current_user

router = APIRouter(
    prefix="/cart",
    tags=["Cart"]
)


@router.post("/add")
async def add_to_cart(
    item: dict,
    current_user=Depends(get_current_user)
):
    pass


@router.get("/")
async def get_cart(
    current_user=Depends(get_current_user)
):
    pass


@router.put("/{cart_item_id}")
async def update_cart_item(
    cart_item_id: str,
    quantity: int,
    current_user=Depends(get_current_user)
):
    pass


@router.delete("/{cart_item_id}")
async def remove_cart_item(
    cart_item_id: str,
    current_user=Depends(get_current_user)
):
    pass