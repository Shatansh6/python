from bson import ObjectId
from fastapi import HTTPException, status

from app.database import db


async def add_to_cart(cart, current_user):

    menu_item = await db.menu_items.find_one(
        {"_id": ObjectId(cart.menu_item_id)}
    )

    if not menu_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Menu item not found"
        )

    cart_data = {
        "user_id": str(current_user["_id"]),
        "menu_item_id": cart.menu_item_id,
        "quantity": cart.quantity
    }

    result = await db.cart.insert_one(cart_data)

    return {
        "message": "Item added to cart",
        "cart_id": str(result.inserted_id)
    }


async def get_cart(current_user):

    cart_items = []

    async for cart in db.cart.find(
        {"user_id": str(current_user["_id"])}
    ):

        menu_item = await db.menu_items.find_one(
            {"_id": ObjectId(cart["menu_item_id"])}
        )

        cart_items.append({
            "cart_id": str(cart["_id"]),
            "menu_item_id": cart["menu_item_id"],
            "name": menu_item["name"],
            "price": menu_item["price"],
            "category": menu_item["category"],
            "quantity": cart["quantity"]
        })

    return cart_items


async def remove_from_cart(cart_id, current_user):

    result = await db.cart.delete_one(
        {
            "_id": ObjectId(cart_id),
            "user_id": str(current_user["_id"])
        }
    )

    if result.deleted_count == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cart item not found"
        )

    return {
        "message": "Item removed from cart"
    }