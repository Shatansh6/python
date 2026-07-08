from bson import ObjectId
from fastapi import HTTPException, status

from app.database import db


async def create_category(category):
    existing = await db.categories.find_one(
        {"name": category.name}
    )

    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Category already exists"
        )

    result = await db.categories.insert_one(
        category.model_dump()
    )

    return {
        "message": "Category created successfully",
        "category_id": str(result.inserted_id)
    }


async def get_categories():
    categories = []

    async for category in db.categories.find():
        category["_id"] = str(category["_id"])
        categories.append(category)

    return categories


async def get_category(category_id: str):
    category = await db.categories.find_one(
        {"_id": ObjectId(category_id)}
    )

    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )

    category["_id"] = str(category["_id"])

    return category


async def update_category(category_id: str, category):
    result = await db.categories.update_one(
        {"_id": ObjectId(category_id)},
        {
            "$set": category.model_dump()
        }
    )

    if result.matched_count == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )

    return {
        "message": "Category updated successfully"
    }


async def delete_category(category_id: str):
    result = await db.categories.delete_one(
        {"_id": ObjectId(category_id)}
    )

    if result.deleted_count == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )

    return {
        "message": "Category deleted successfully"
    }