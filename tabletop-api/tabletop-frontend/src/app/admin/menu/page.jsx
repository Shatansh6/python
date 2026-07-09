"use client";

import { useEffect, useState } from "react";
import api from "@/services/api";

export default function AdminMenu() {
  const [menu, setMenu] = useState([]);
  const [categories, setCategories] = useState([]);

  const [form, setForm] = useState({
    name: "",
    price: "",
    category: "",
  });

  const [editingId, setEditingId] = useState(null);

  useEffect(() => {
    fetchMenu();
    fetchCategories();
  }, []);

  const fetchMenu = async () => {
    try {
      const res = await api.get("/menu");
      setMenu(res.data);
    } catch (error) {
      console.error(error);
      alert("Failed to fetch menu");
    }
  };

  const fetchCategories = async () => {
    try {
      const res = await api.get("/categories");
      setCategories(res.data);
    } catch (error) {
      console.error(error);
    }
  };

  const handleChange = (e) => {
    setForm({
      ...form,
      [e.target.name]: e.target.value,
    });
  };

  const handleSubmit = async () => {
    if (!form.name || !form.price || !form.category) {
      alert("Please fill all fields");
      return;
    }

    try {
      if (editingId) {
        await api.put(`/menu/${editingId}`, {
          ...form,
          price: Number(form.price),
        });

        alert("Menu item updated successfully");
      } else {
        await api.post("/menu", {
          ...form,
          price: Number(form.price),
        });

        alert("Menu item created successfully");
      }

      setForm({
        name: "",
        price: "",
        category: "",
      });

      setEditingId(null);

      fetchMenu();
    } catch (error) {
      console.error(error);

      alert(
        error.response?.data?.detail ||
          "Something went wrong"
      );
    }
  };

  const handleEdit = (item) => {
    setEditingId(item._id);

    setForm({
      name: item.name,
      price: item.price,
      category: item.category,
    });

    window.scrollTo({
      top: 0,
      behavior: "smooth",
    });
  };

  const handleDelete = async (id) => {
    if (!confirm("Delete this menu item?")) return;

    try {
      await api.delete(`/menu/${id}`);

      alert("Menu item deleted");

      fetchMenu();
    } catch (error) {
      console.error(error);

      alert(
        error.response?.data?.detail ||
          "Delete failed"
      );
    }
  };

  return (
    <div className="min-h-screen bg-slate-100">

      <div className="bg-blue-700 text-white shadow">

        <div className="max-w-7xl mx-auto px-6 py-6">

          <h1 className="text-4xl font-bold">
            Admin Dashboard
          </h1>

          <p className="mt-2 text-blue-100">
            Manage Restaurant Menu
          </p>

        </div>

      </div>

      <div className="max-w-7xl mx-auto p-6">

        {/* Form */}

        <div className="bg-white rounded-xl shadow p-6 mb-8">

          <h2 className="text-2xl font-semibold mb-6">
            {editingId ? "Update Menu Item" : "Add Menu Item"}
          </h2>

          <div className="grid md:grid-cols-4 gap-4">

            <input
              type="text"
              name="name"
              placeholder="Item Name"
              value={form.name}
              onChange={handleChange}
              className="border rounded-lg px-4 py-3"
            />

            <input
              type="number"
              name="price"
              placeholder="Price"
              value={form.price}
              onChange={handleChange}
              className="border rounded-lg px-4 py-3"
            />

            <select
              name="category"
              value={form.category}
              onChange={handleChange}
              className="border rounded-lg px-4 py-3"
            >
              <option value="">
                Select Category
              </option>

              {categories.map((cat) => (
                <option
                  key={cat._id}
                  value={cat.name}
                >
                  {cat.name}
                </option>
              ))}

            </select>

            <button
              onClick={handleSubmit}
              className="bg-blue-600 hover:bg-blue-700 text-white rounded-lg"
            >
              {editingId ? "Update" : "Add"}
            </button>

          </div>

        </div>

        {/* Table */}

        <div className="bg-white rounded-xl shadow overflow-hidden">

          <table className="w-full">

            <thead className="bg-gray-100">

              <tr>

                <th className="text-left px-6 py-4">
                  Item
                </th>

                <th className="text-left px-6 py-4">
                  Price
                </th>

                <th className="text-left px-6 py-4">
                  Category
                </th>

                <th className="text-center px-6 py-4">
                  Actions
                </th>

              </tr>

            </thead>

            <tbody>

              {menu.map((item) => (

                <tr
                  key={item._id}
                  className="border-t hover:bg-gray-50"
                >

                  <td className="px-6 py-4 font-medium">
                    {item.name}
                  </td>

                  <td className="px-6 py-4">
                    ₹{item.price}
                  </td>

                  <td className="px-6 py-4">
                    {item.category}
                  </td>

                  <td className="px-6 py-4">

                    <div className="flex justify-center gap-3">

                      <button
                        onClick={() => handleEdit(item)}
                        className="bg-yellow-500 hover:bg-yellow-600 text-white px-4 py-2 rounded"
                      >
                        Edit
                      </button>

                      <button
                        onClick={() => handleDelete(item._id)}
                        className="bg-red-500 hover:bg-red-600 text-white px-4 py-2 rounded"
                      >
                        Delete
                      </button>

                    </div>

                  </td>

                </tr>

              ))}

            </tbody>

          </table>

        </div>

      </div>

    </div>
  );
}