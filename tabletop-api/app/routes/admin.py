from fastapi import APIRouter, Depends

from app.auth.dependencies import require_admin

router = APIRouter(
    prefix="/admin",
    tags=["Admin"]
)


@router.patch("/orders/{order_id}")
async def update_order_status(
    order_id: str,
    status: str,
    admin=Depends(require_admin)
):
    pass


@router.get("/revenue")
async def total_revenue(
    admin=Depends(require_admin)
):
    pass


@router.get("/top-selling")
async def top_selling_items(
    admin=Depends(require_admin)
):
    pass