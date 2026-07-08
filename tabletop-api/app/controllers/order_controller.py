from bson import ObjectId
from fastapi import HTTPException, status

from app.database import db


async def place_order(current_user):

    cart_items = []

    async for cart in db.cart.find(
        {"user_id": str(current_user["_id"])}
    ):
        cart_items.append(cart)

    if not cart_items:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cart is empty"
        )

    order_items = []
    total_amount = 0

    for cart in cart_items:

        menu_item = await db.menu_items.find_one(
            {"_id": ObjectId(cart["menu_item_id"])}
        )

        if menu_item:

            subtotal = menu_item["price"] * cart["quantity"]

            total_amount += subtotal

            order_items.append({
                "menu_item_id": cart["menu_item_id"],
                "name": menu_item["name"],
                "price": menu_item["price"],
                "quantity": cart["quantity"]
            })

    order = {
        "user_id": str(current_user["_id"]),
        "items": order_items,
        "total_amount": total_amount,
        "status": "Placed"
    }

    result = await db.orders.insert_one(order)

    await db.cart.delete_many(
        {"user_id": str(current_user["_id"])}
    )

    return {
        "message": "Order placed successfully",
        "order_id": str(result.inserted_id)
    }


async def get_orders(current_user):

    orders = []

    async for order in db.orders.find(
        {"user_id": str(current_user["_id"])}
    ):

        order["_id"] = str(order["_id"])

        orders.append(order)

    return orders


async def get_order(order_id, current_user):

    order = await db.orders.find_one(
        {
            "_id": ObjectId(order_id),
            "user_id": str(current_user["_id"])
        }
    )

    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )

    order["_id"] = str(order["_id"])

    return order