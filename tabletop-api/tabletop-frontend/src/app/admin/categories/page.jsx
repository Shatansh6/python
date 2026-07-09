"use client";

import { useEffect, useState } from "react";
import api from "@/services/api";

export default function AdminCategories() {
  const [categories, setCategories] = useState([]);
  const [name, setName] = useState("");
  const [editingId, setEditingId] = useState(null);

  useEffect(() => {
    fetchCategories();
  }, []);

  const fetchCategories = async () => {
    try {
      const res = await api.get("/categories");
      setCategories(res.data);
    } catch (error) {
      console.error(error);
      alert("Failed to load categories");
    }
  };

  const handleSubmit = async () => {
    if (!name.trim()) {
      alert("Category name is required");
      return;
    }

    try {
      if (editingId) {
        await api.put(`/categories/${editingId}`, {
          name,
        });

        alert("Category updated successfully");
      } else {
        await api.post("/categories", {
          name,
        });

        alert("Category created successfully");
      }

      setName("");
      setEditingId(null);
      fetchCategories();

    } catch (error) {
      console.error(error);
      alert(
        error.response?.data?.detail ||
        "Something went wrong"
      );
    }
  };

  const handleEdit = (category) => {
    setEditingId(category._id);
    setName(category.name);
  };

  const handleDelete = async (id) => {

    if (!confirm("Delete this category?")) return;

    try {

      await api.delete(`/categories/${id}`);

      alert("Category deleted");

      fetchCategories();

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

      <div className="bg-blue-700 text-white py-6 shadow">

        <div className="max-w-6xl mx-auto px-6">

          <h1 className="text-4xl font-bold">
            Admin Dashboard
          </h1>

          <p className="mt-2 text-blue-100">
            Manage Restaurant Categories
          </p>

        </div>

      </div>

      <div className="max-w-6xl mx-auto p-6">

        <div className="bg-white rounded-xl shadow p-6 mb-8">

          <h2 className="text-2xl font-semibold mb-5">
            {editingId ? "Update Category" : "Add Category"}
          </h2>

          <div className="flex gap-4">

            <input
              type="text"
              placeholder="Category Name"
              value={name}
              onChange={(e) => setName(e.target.value)}
              className="flex-1 border rounded-lg px-4 py-3"
            />

            <button
              onClick={handleSubmit}
              className="bg-blue-600 hover:bg-blue-700 text-white px-8 rounded-lg"
            >
              {editingId ? "Update" : "Add"}
            </button>

          </div>

        </div>

        <div className="bg-white rounded-xl shadow overflow-hidden">

          <table className="w-full">

            <thead className="bg-gray-100">

              <tr>

                <th className="text-left px-6 py-4">
                  Category
                </th>

                <th className="text-center px-6 py-4">
                  Actions
                </th>

              </tr>

            </thead>

            <tbody>

              {categories.map((category) => (

                <tr
                  key={category._id}
                  className="border-t"
                >

                  <td className="px-6 py-4 font-medium">
                    {category.name}
                  </td>

                  <td className="px-6 py-4">

                    <div className="flex justify-center gap-3">

                      <button
                        onClick={() => handleEdit(category)}
                        className="bg-yellow-500 hover:bg-yellow-600 text-white px-4 py-2 rounded"
                      >
                        Edit
                      </button>

                      <button
                        onClick={() => handleDelete(category._id)}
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