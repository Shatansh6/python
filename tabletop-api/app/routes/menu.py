from fastapi import APIRouter, Depends

from app.auth.dependencies import require_admin

router = APIRouter(
    prefix="/menu",
    tags=["Menu"]
)


@router.post("/")
async def create_menu_item(
    item: dict,
    admin=Depends(require_admin)
):
    pass


@router.get("/")
async def get_menu():
    pass


@router.get("/{item_id}")
async def get_menu_item(item_id: str):
    pass


@router.put("/{item_id}")
async def update_menu_item(
    item_id: str,
    item: dict,
    admin=Depends(require_admin)
):
    pass


@router.delete("/{item_id}")
async def delete_menu_item(
    item_id: str,
    admin=Depends(require_admin)
):
    pass