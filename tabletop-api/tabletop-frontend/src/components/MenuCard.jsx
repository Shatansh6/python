"use client";

export default function MenuCard({ item, onAddToCart }) {
  return (
    <div className="bg-white rounded-xl shadow hover:shadow-xl transition duration-300 p-6">

      <div className="flex justify-between items-start">

        <div>

          <h2 className="text-2xl font-bold">
            {item.name}
          </h2>

          <p className="text-gray-500 mt-2">
            {item.category}
          </p>

        </div>

        <div className="bg-green-100 text-green-700 px-4 py-2 rounded-full font-bold">
          ₹ {item.price}
        </div>

      </div>

      <button
        onClick={() => onAddToCart(item)}
        className="mt-8 w-full bg-blue-600 hover:bg-blue-700 text-white py-3 rounded-lg font-semibold transition"
      >
        Add To Cart
      </button>

    </div>
  );
}