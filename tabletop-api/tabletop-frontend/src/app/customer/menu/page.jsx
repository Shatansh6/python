"use client";

import { useCallback, useEffect, useMemo, useState } from "react";
import api from "@/services/api";
import MenuCard from "@/components/MenuCard";

export default function CustomerMenu() {
  const [menu, setMenu] = useState([]);

  const [search, setSearch] = useState("");
  const [category, setCategory] = useState("All");

  const fetchMenu = useCallback(async () => {
    const res = await api.get("/menu");
    setMenu(res.data);
  }, []);

  useEffect(() => {
    void fetchMenu();
  }, [fetchMenu]);

  const filteredMenu = useMemo(() => {
    let data = [...menu];

    if (category !== "All") {
      data = data.filter((item) => item.category === category);
    }

    if (search) {
      data = data.filter((item) =>
        item.name.toLowerCase().includes(search.toLowerCase()),
      );
    }

    return data;
  }, [search, category, menu]);

  const addToCart = async (item) => {
    const menuItemId = item._id || item.id;

    if (!menuItemId) {
      alert("This menu item is missing an id.");
      return;
    }

    try {
      const response = await api.post("/cart/add", {
        menu_item_id: menuItemId,
        quantity: 1,
      });

      alert(response.data.message);
    } catch (error) {
      console.error(error);

      alert(
        error.response?.data?.detail ||
          error.response?.data?.message ||
          "Failed to add item to cart",
      );
    }
  };

  const categories = ["All", ...new Set(menu.map((item) => item.category))];

  return (
  <div className="min-h-screen bg-slate-100">

    {/* Header */}
    <header className="sticky top-0 z-50 bg-white shadow-sm border-b">
      <div className="max-w-7xl mx-auto px-6 py-4 flex items-center justify-between">

        <div>
          <h1 className="text-3xl font-bold text-blue-700">
            🍽️ TableTop Restaurant
          </h1>

          <p className="text-gray-500 text-sm">
            Fresh Food • Fast Delivery
          </p>
        </div>

        <button
          onClick={() => (window.location.href = "/customer/cart")}
          className="bg-blue-600 hover:bg-blue-700 text-white px-6 py-3 rounded-lg font-medium shadow"
        >
          🛒 Go To Cart
        </button>

      </div>
    </header>

    <div className="max-w-7xl mx-auto px-6 py-8">

      {/* Stats */}

      <div className="grid md:grid-cols-2 gap-6 mb-8">

        <div className="bg-white rounded-xl shadow p-6">

          <p className="text-gray-500">
            Total Menu Items
          </p>

          <h2 className="text-3xl font-bold text-blue-700 mt-2">
            {menu.length}
          </h2>

        </div>

        <div className="bg-white rounded-xl shadow p-6">

          <p className="text-gray-500">
            Categories
          </p>

          <h2 className="text-3xl font-bold text-green-600 mt-2">
            {categories.length - 1}
          </h2>

        </div>

      </div>

      {/* Search */}

      <div className="bg-white rounded-xl shadow p-6 mb-8">

        <div className="flex flex-col md:flex-row gap-4">

          <input
            type="text"
            placeholder="🔍 Search your favourite food..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            className="flex-1 border rounded-lg px-4 py-3 focus:outline-none focus:ring-2 focus:ring-blue-500"
          />

          <select
            value={category}
            onChange={(e) => setCategory(e.target.value)}
            className="border rounded-lg px-4 py-3 focus:outline-none focus:ring-2 focus:ring-blue-500"
          >
            {categories.map((cat) => (
              <option key={cat}>
                {cat}
              </option>
            ))}
          </select>

        </div>

      </div>

      {/* Menu */}

      {filteredMenu.length === 0 ? (

        <div className="bg-white rounded-xl shadow p-12 text-center">

          <h2 className="text-2xl font-semibold mb-2">
            No Food Found 🍔
          </h2>

          <p className="text-gray-500">
            Try searching with another keyword.
          </p>

        </div>

      ) : (

        <div className="grid gap-8 sm:grid-cols-2 lg:grid-cols-3">

          {filteredMenu.map((item) => {

            const menuItemId = item._id || item.id;

            return (
              <MenuCard
                key={menuItemId}
                item={item}
                onAddToCart={addToCart}
              />
            );

          })}

        </div>

      )}

    </div>

  </div>
);
}
