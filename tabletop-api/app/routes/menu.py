from fastapi import APIRouter, Depends

from app.auth.dependencies import require_admin
from app.controllers.menu_controller import (
    create_menu_item,
    get_menu,
    update_menu_item,
    delete_menu_item,
)
from app.schemas.menu import (
    MenuItemCreate,
    MenuItemUpdate,
)

router = APIRouter(
    prefix="/menu",
    tags=["Menu"]
)


@router.post("/")
async def create(
    item: MenuItemCreate,
    admin=Depends(require_admin)
):
    return await create_menu_item(item)


@router.get("/")
async def get_all():
    return await get_menu()


@router.put("/{item_id}")
async def update(
    item_id: str,
    item: MenuItemUpdate,
    admin=Depends(require_admin)
):
    return await update_menu_item(item_id, item)


@router.delete("/{item_id}")
async def delete(
    item_id: str,
    admin=Depends(require_admin)
):
    return await delete_menu_item(item_id)