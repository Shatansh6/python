from bson import ObjectId
from fastapi import HTTPException, status

from app.database import db


async def create_menu_item(item):

    menu_item = item.model_dump()

    result = await db.menu_items.insert_one(menu_item)

    return {
        "message": "Menu item created successfully",
        "item_id": str(result.inserted_id)
    }


async def get_menu():

    items = []

    async for item in db.menu_items.find():

        item["id"] = str(item.pop("_id"))

        items.append(item)

    return items


async def update_menu_item(item_id, item):

    result = await db.menu_items.update_one(
        {"_id": ObjectId(item_id)},
        {"$set": item.model_dump()}
    )

    if result.matched_count == 0:
        raise HTTPException(
            status_code=404,
            detail="Menu item not found"
        )

    return {
        "message": "Menu item updated successfully"
    }


async def delete_menu_item(item_id):

    result = await db.menu_items.delete_one(
        {"_id": ObjectId(item_id)}
    )

    if result.deleted_count == 0:
        raise HTTPException(
            status_code=404,
            detail="Menu item not found"
        )

    return {
        "message": "Menu item deleted successfully"
    }