"use client";

import { useCallback, useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import api from "@/services/api";

export default function CartPage() {
  const router = useRouter();

  const [cart, setCart] = useState([]);
  const [loading, setLoading] = useState(true);
  const [placingOrder, setPlacingOrder] = useState(false);

  const fetchCart = useCallback(async () => {
    try {
      const res = await api.get("/cart");
      setCart(res.data);
    } catch (error) {
      console.error(error);
      alert("Failed to load cart");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    fetchCart();
  }, [fetchCart]);

  const removeItem = async (cartId) => {
    try {
      await api.delete(`/cart/${cartId}`);

      setCart((prev) =>
        prev.filter((item) => item.cart_id !== cartId)
      );

      alert("Item removed from cart");
    } catch (error) {
      console.error(error);
      alert(
        error.response?.data?.detail || "Failed to remove item"
      );
    }
  };

  const placeOrder = async () => {
    if (cart.length === 0) {
      alert("Your cart is empty");
      return;
    }

    const confirmOrder = window.confirm(
      "Are you sure you want to place this order?"
    );

    if (!confirmOrder) return;

    try {
      setPlacingOrder(true);

      const res = await api.post("/orders");

      alert(res.data.message);

      setCart([]);

      router.push("/customer/orders");
    } catch (error) {
      console.error(error);

      alert(
        error.response?.data?.detail ||
        "Failed to place order"
      );
    } finally {
      setPlacingOrder(false);
    }
  };

  const totalAmount = cart.reduce(
    (sum, item) => sum + item.price * item.quantity,
    0
  );

  const totalItems = cart.reduce(
    (sum, item) => sum + item.quantity,
    0
  );

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center text-xl font-semibold">
        Loading Cart...
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-100 py-10">
      <div className="max-w-5xl mx-auto px-4">

        <h1 className="text-4xl font-bold mb-8">
          🛒 My Cart
        </h1>

        {cart.length === 0 ? (
          <div className="bg-white rounded-xl shadow p-10 text-center">

            <h2 className="text-2xl font-semibold mb-2">
              Your cart is empty
            </h2>

            <p className="text-gray-500 mb-6">
              Add some delicious food from the menu.
            </p>

            <button
              onClick={() => router.push("/customer/menu")}
              className="bg-blue-600 hover:bg-blue-700 text-white px-6 py-3 rounded-lg"
            >
              Browse Menu
            </button>

          </div>
        ) : (
          <>
            <div className="space-y-5">

              {cart.map((item) => (
                <div
                  key={item.cart_id}
                  className="bg-white rounded-xl shadow p-6 flex justify-between items-center"
                >
                  <div>

                    <h2 className="text-2xl font-semibold">
                      {item.name}
                    </h2>

                    <p className="text-gray-500 mt-1">
                      Category : {item.category}
                    </p>

                    <p className="mt-2">
                      Quantity : {item.quantity}
                    </p>

                    <p className="mt-2 text-xl font-bold text-green-600">
                      ₹ {item.price}
                    </p>

                  </div>

                  <button
                    onClick={() => removeItem(item.cart_id)}
                    className="bg-red-500 hover:bg-red-600 text-white px-5 py-2 rounded-lg transition"
                  >
                    Remove
                  </button>
                </div>
              ))}

            </div>

            <div className="bg-white rounded-xl shadow mt-8 p-6">

              <div className="flex justify-between text-lg mb-3">
                <span>Total Items</span>
                <span>{totalItems}</span>
              </div>

              <div className="flex justify-between text-2xl font-bold mb-6">
                <span>Total Amount</span>
                <span>₹ {totalAmount}</span>
              </div>

              <button
                onClick={placeOrder}
                disabled={placingOrder}
                className="w-full bg-green-600 hover:bg-green-700 disabled:bg-gray-400 text-white py-4 rounded-lg text-lg transition"
              >
                {placingOrder ? "Placing Order..." : "Place Order"}
              </button>

            </div>
          </>
        )}

      </div>
    </div>
  );
}