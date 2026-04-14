from abc import ABC, abstractmethod
import itertools

class Product:
    _id_iter = itertools.count(1)  

    def __init__(self, name, price):
        self.id = next(Product._id_iter)
        self.name = name
        self.price = price

    def get_info(self):
        return f"{self.name} (Price: ${self.price})"

class Electronics(Product):
    def __init__(self, name, price, warranty):
        super().__init__(name, price)
        self.warranty = warranty  

    def get_info(self):
        return f"Electronics: {self.name}, Price: ${self.price}, Warranty: {self.warranty} years"

class Clothing(Product):
    def __init__(self, name, price, size):
        super().__init__(name, price)
        self.size = size  

    def get_info(self):
        return f"Clothing: {self.name}, Price: ${self.price}, Size: {self.size}" 


class User:
    _id_iter = itertools.count(1)  

    def __init__(self, name, balance=0):
        self.id = next(User._id_iter)
        self.name = name
        self.__balance = balance  

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, amount):
        if amount < 0:
            raise ValueError("Баланс не может быть отрицательным")
        self.__balance = amount

    def add_balance(self, amount):
        if amount <= 0:
            print("Сумма должна быть положительной")
            return
        self.__balance += amount
        print(f"Баланс обновлен. Новый баланс: ${self.__balance}")

    def buy(self, total_amount):
        if self.__balance >= total_amount:
            self.__balance -= total_amount
            print(f"Покупка успешна! Остаток баланса: ${self.__balance}")
            return True
        else:
            print("Недостаточно средств!")
            return False


class Cart:
    def __init__(self, user):
        self.user = user
        self.products = []  

    def add_product(self, product):
        self.products.append(product)
        print(f"Добавлен {product.name} в корзину")

    def remove_product(self, product_id):
        for p in self.products:
            if p.id == product_id:
                self.products.remove(p)
                print(f"Удален {p.name} из корзины")
                return
        print("Товар не найден в корзине")

    def get_total_price(self):
        return sum(p.price for p in self.products)  

    def show_cart(self):
        if not self.products:
            print("Корзина пуста")
            return
        print("Корзина:")
        for p in self.products:
            print(f"{p.get_info()}")
        print(f"Итого: ${self.get_total_price()}")


class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class CardPayment(Payment):
    def pay(self, amount):
        print(f"Оплачено ${amount} с помощью карты")

class CryptoPayment(Payment):
    def pay(self, amount):
        print(f"Оплачено ${amount} с помощью криптовалюты")



def main():
    
    products = [
        Electronics("Laptop", 1200, 2),
        Electronics("Headphones", 150, 1),
        Clothing("T-Shirt", 25, "M"),
        Clothing("Jeans", 50, "L"),
        Electronics("Smartphone", 800, 3)
    ]

    print("Добро пожаловать в онлайн-магазин!")
    name = input("Введите ваше имя для регистрации: ")
    user = User(name, balance=500)  
    cart = Cart(user)

    while True:
        
        print("\nМеню:")
        print("1. Показать товары")
        print("2. Добавить товар в корзину")
        print("3. Посмотреть корзину")
        print("4. Оформить заказ")
        print("5. Пополнить баланс")
        print("6. Выход")

        choice = input("Выберите опцию: ")

        try:
            if choice == '1':
                print("Доступные товары:")
                for p in products:
                    print(f"ID: {p.id}, {p.get_info()}")

            elif choice == '2':
                prod_id = int(input("Введите ID товара для добавления: "))
                found = next((p for p in products if p.id == prod_id), None)
                if found:
                    cart.add_product(found)
                else:
                    print("Товар не найден")

            elif choice == '3':
                cart.show_cart()

            elif choice == '4':
                total = cart.get_total_price()
                print(f"Сумма к оплате: ${total}")
                if total == 0:
                    print("Корзина пуста")
                    continue

                print("Методы оплаты:")
                print("1. Карта")
                print("2. Криптовалюта")
                pay_choice = input("Выберите способ оплаты: ")

                if user.buy(total):
                    if pay_choice == '1':
                        payment = CardPayment()
                    elif pay_choice == '2':
                        payment = CryptoPayment()
                    else:
                        print("Неверный метод оплаты")
                        continue
                    payment.pay(total)
                    cart.products.clear()  

            elif choice == '5':
                amount = float(input("Введите сумму для пополнения: "))
                user.add_balance(amount)

            elif choice == '6':
                print("До свидания!")
                break

            else:
                print("Неверный выбор")

        except Exception as e:
            print(f"Ошибка: {e}")

if __name__ == "__main__":
    main()