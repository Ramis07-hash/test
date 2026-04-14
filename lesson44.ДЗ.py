from abc import ABC, abstractmethod
import uuid

# =========================
# PRODUCT (Базовый класс)
# =========================
class Product:
    def __init__(self, name, price):
        self.id = str(uuid.uuid4())[:8]
        self.name = name
        self.price = price

    def get_info(self):
        return f"{self.name} - {self.price}$"


# =========================
# НАСЛЕДОВАНИЕ
# =========================
class Electronics(Product):
    def __init__(self, name, price, warranty):
        super().__init__(name, price)
        self.warranty = warranty

    def get_info(self):
        return f"[Electronics] {self.name} - {self.price}$ (Warranty: {self.warranty} years)"


class Clothing(Product):
    def __init__(self, name, price, size):
        super().__init__(name, price)
        self.size = size

    def get_info(self):
        return f"[Clothing] {self.name} - {self.price}$ (Size: {self.size})"


# =========================
# CART
# =========================
class Cart:
    def __init__(self, user):
        self.user = user
        self.products = []

    def add_product(self, product):
        self.products.append(product)
        print("Товар добавлен в корзину")

    def remove_product(self, product_id):
        for p in self.products:
            if p.id == product_id:
                self.products.remove(p)
                print("Удалено")
                return
        print("Товар не найден")

    def get_total_price(self):
        return sum(p.price for p in self.products)

    def show_cart(self):
        if not self.products:
            print("Корзина пуста")
            return
        for p in self.products:
            print(p.get_info())
        print(f"Итого: {self.get_total_price()}$")


# =========================
# USER (ИНКАПСУЛЯЦИЯ)
# =========================
class User:
    def __init__(self, name):
        self.id = str(uuid.uuid4())[:8]
        self.name = name
        self.__balance = 0
        self.cart = Cart(self)

    # getter
    def get_balance(self):
        return self.__balance

    # setter
    def set_balance(self, amount):
        if amount >= 0:
            self.__balance = amount

    def add_balance(self, amount):
        self.__balance += amount

    def buy(self, amount, payment_method):
        if self.__balance >= amount:
            payment_method.pay(amount)
            self.__balance -= amount
            print("Покупка успешна!")
            self.cart.products.clear()
        else:
            print("Недостаточно средств!")


# =========================
# АБСТРАКЦИЯ
# =========================
class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass


class CardPayment(Payment):
    def pay(self, amount):
        print(f"Оплата картой: {amount}$")


class CryptoPayment(Payment):
    def pay(self, amount):
        print(f"Оплата криптовалютой: {amount}$")


# =========================
# ДАННЫЕ
# =========================
products = [
    Electronics("Laptop", 1000, 2),
    Electronics("Phone", 700, 1),
    Clothing("T-shirt", 25, "M"),
    Clothing("Jeans", 60, "L"),
    Electronics("Headphones", 150, 1),
]


# =========================
# МЕНЮ
# =========================
def show_products():
    print("\nСписок товаров:")
    for i, p in enumerate(products):
        print(f"{i + 1}. {p.get_info()}")


def main():
    name = input("Введите имя: ")
    user = User(name)

    try:
        balance = float(input("Введите начальный баланс: "))
        user.set_balance(balance)
    except:
        print("Ошибка ввода, баланс = 0")

    while True:
        print("\n1. Показать товары")
        print("2. Добавить в корзину")
        print("3. Посмотреть корзину")
        print("4. Оплатить")
        print("5. Выход")

        choice = input("Выбор: ")

        try:
            if choice == "1":
                show_products()

            elif choice == "2":
                show_products()
                idx = int(input("Введите номер товара: ")) - 1
                user.cart.add_product(products[idx])

            elif choice == "3":
                user.cart.show_cart()

            elif choice == "4":
                total = user.cart.get_total_price()
                print(f"Сумма к оплате: {total}$")

                print("1. Карта")
                print("2. Крипта")
                method = input("Выбор: ")

                if method == "1":
                    payment = CardPayment()
                else:
                    payment = CryptoPayment()

                user.buy(total, payment)

            elif choice == "5":
                print("Выход...")
                break

            else:
                print("Неверный выбор")

        except Exception as e:
            print("Ошибка:", e)


if __name__ == "__main__":
    main()