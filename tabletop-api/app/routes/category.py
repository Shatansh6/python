from fastapi import APIRouter, Depends, HTTPException, status
from bson import ObjectId

from app.database import db
from app.auth.dependencies import get_current_user, require_admin

router = APIRouter(
    prefix="/categories",
    tags=["Categories"]
)


@router.post("/")
async def create_category(
    category: dict,
    admin=Depends(require_admin)
):
    pass


@router.get("/")
async def get_categories():
    pass


@router.get("/{category_id}")
async def get_category(category_id: str):
    pass


@router.put("/{category_id}")
async def update_category(
    category_id: str,
    category: dict,
    admin=Depends(require_admin)
):
    pass


@router.delete("/{category_id}")
async def delete_category(
    category_id: str,
    admin=Depends(require_admin)
):
    pass