from fastapi import APIRouter, Depends

from app.auth.dependencies import require_admin
from app.controllers.category_controller import (
    create_category,
    get_categories,
    get_category,
    update_category,
    delete_category,
)
from app.schemas.category import (
    CategoryCreate,
    CategoryUpdate,
)

router = APIRouter(
    prefix="/categories",
    tags=["Categories"]
)


@router.post("/")
async def create(
    category: CategoryCreate,
    admin=Depends(require_admin)
):
    return await create_category(category)


@router.get("/")
async def get_all():
    return await get_categories()


@router.get("/{category_id}")
async def get_one(category_id: str):
    return await get_category(category_id)


@router.put("/{category_id}")
async def update(
    category_id: str,
    category: CategoryUpdate,
    admin=Depends(require_admin)
):
    return await update_category(category_id, category)


@router.delete("/{category_id}")
async def delete(
    category_id: str,
    admin=Depends(require_admin)
):
    return await delete_category(category_id)