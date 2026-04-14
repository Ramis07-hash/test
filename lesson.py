import { useState } from "react";
import { Card, CardContent } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { ShoppingCart, Plus, Minus } from "lucide-react";
import { motion } from "framer-motion";

const products = [
  { id: 1, name: "Футболка", price: 800, img: "https://via.placeholder.com/300" },
  { id: 2, name: "Кроссовка", price: 3500, img: "https://via.placeholder.com/300" },
  { id: 3, name: "Сумка", price: 2200, img: "https://via.placeholder.com/300" },
];

export default function OnlineShop() {
  const [cart, setCart] = useState([]);

  const addToCart = (product) => {
    setCart((prev) => {
      const exists = prev.find((p) => p.id === product.id);
      if (exists) {
        return prev.map((p) =>
          p.id === product.id ? { ...p, qty: p.qty + 1 } : p
        );
      }
      return [...prev, { ...product, qty: 1 }];
    });
  };

  const removeFromCart = (id) => {
    setCart((prev) =>
      prev
        .map((p) => (p.id === id ? { ...p, qty: p.qty - 1 } : p))
        .filter((p) => p.qty > 0)
    );
  };

  const total = cart.reduce((sum, p) => sum + p.price * p.qty, 0);

  return (
    <div className="min-h-screen bg-gray-50 p-6">
      <h1 className="text-3xl font-bold mb-6"> Онлайн Магазин</h1>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {products.map((p) => (
          <motion.div
            key={p.id}
            whileHover={{ scale: 1.03 }}
            className="rounded-2xl shadow"
          >
            <Card className="rounded-2xl">
              <img src={p.img} alt={p.name} className="rounded-t-2xl" />
              <CardContent className="p-4">
                <h2 className="text-xl font-semibold">{p.name}</h2>
                <p className="text-gray-600">{p.price} сом</p>
                <Button
                  className="mt-3 w-full flex gap-2"
                  onClick={() => addToCart(p)}
                >
                  <Plus size={16} /> Себетке кошуу
                </Button>
              </CardContent>
            </Card>
          </motion.div>
        ))}
      </div>

      <div className="mt-10 bg-white p-5 rounded-2xl shadow">
        <h2 className="text-2xl font-bold mb-4 flex items-center gap-2">
          <ShoppingCart /> Себет
        </h2>

        {cart.length === 0 && <p>Себет бош.</p>}

        {cart.map((item) => (
          <div
            key={item.id}
            className="flex justify-between items-center mb-3 border-b pb-2"
          >
            <span>{item.name}</span>
            <div className="flex items-center gap-2">
              <Button size="sm" onClick={() => removeFromCart(item.id)}>
                <Minus size={14} />
              </Button>
              <span>{item.qty}</span>
              <Button size="sm" onClick={() => addToCart(item)}>
                <Plus size={14} />
              </Button>
            </div>
          </div>
        ))}

        <div className="text-xl font-bold mt-4">Жалпы: {total} сом</div>
      </div>
    </div>
  );
}
