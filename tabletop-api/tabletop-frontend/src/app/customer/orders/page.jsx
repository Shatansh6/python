"use client";

import { useEffect, useState } from "react";
import api from "@/services/api";

export default function OrdersPage() {
  const [orders, setOrders] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchOrders();
  }, []);

  const fetchOrders = async () => {
    try {
      const res = await api.get("/orders");
      setOrders(res.data);
    } catch (error) {
      console.error(error);
      alert("Failed to fetch orders");
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center text-xl">
        Loading Orders...
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-100 py-10">

      <div className="max-w-5xl mx-auto">

        <h1 className="text-4xl font-bold mb-8">
          📦 My Orders
        </h1>

        {orders.length === 0 ? (
          <div className="bg-white rounded-lg shadow p-10 text-center">
            <h2 className="text-2xl font-semibold">
              No Orders Yet
            </h2>
          </div>
        ) : (
          <div className="space-y-6">

            {orders.map((order) => (

              <div
                key={order._id}
                className="bg-white rounded-xl shadow p-6"
              >

                <div className="flex justify-between mb-4">

                  <div>

                    <h2 className="text-xl font-bold">
                      Order ID
                    </h2>

                    <p className="text-gray-500">
                      {order._id}
                    </p>

                  </div>

                  <span className="bg-green-100 text-green-700 px-4 py-2 rounded-full font-semibold h-fit">
                    {order.status}
                  </span>

                </div>

                <hr className="mb-4"/>

                {order.items.map((item, index) => (

                  <div
                    key={index}
                    className="flex justify-between py-2"
                  >

                    <div>

                      <h3 className="font-semibold">
                        {item.name}
                      </h3>

                      <p className="text-gray-500">
                        Quantity : {item.quantity}
                      </p>

                    </div>

                    <p className="font-semibold">
                      ₹ {item.price}
                    </p>

                  </div>

                ))}

                <hr className="my-4"/>

                <div className="flex justify-between text-xl font-bold">

                  <span>Total</span>

                  <span>
                    ₹ {order.total_amount}
                  </span>

                </div>

              </div>

            ))}

          </div>
        )}

      </div>

    </div>
  );
}