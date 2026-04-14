# class User:  #  чертеж 
#     def __init__(self, username, age):
#         self.username = username
#         self.age = age

#     def hello(self):
#         return f"{self.username}, {self.age}"

# user1 = User("Bob", "15")

# print(user1.username)
# print(user1.age)

# print(user1.hello())

# user1 = User() # экземпляр класса
# user2 = User() # экземпляр класса
# user3 = User() # экземпляр класса





# class Car:
#     def __init__(self, brand, speed):
#         self.brand = brand
#         self.speed = speed

#     def drive(self):
#         print(f"{self.brand}, едет со скоростью {self.speed}")


# bmw = Car("bmw", "23")
# bmw.drive()


# class BankAccount:
#     def __init__(self, owner, balance=0):
#         self.owner = owner
#         self.balance = balance

#     def deposit(self, amount):
#         if amount > 0:
#             self.balance += amount
#             print(f"Пополнение: +{amount}. Баланс: {self.balance}")
#         else:
#             print("Сумма должна быть положительной")

#     def withdraw(self, amount):
#         if amount > 0:
#             if amount <= self.balance:
#                 self.balance -= amount
#                 print(f"Снятие: -{amount}. Баланс: {self.balance}")
#             else:
#                 print("Недостаточно средств")
#         else:
#             print("Сумма должна быть положительной")

# acc = BankAccount("Айбек", 4000)

# acc.deposit(500)
# acc.withdraw(300)
# acc.withdraw(1500)









# from abc import ABC, abstractmethod
# import itertools

# # ------------------- Product Classes -------------------
# class Product:
#     _id_iter = itertools.count(1)  # уникальные id

#     def __init__(self, name, price):
#         self.id = next(Product._id_iter)
#         self.name = name
#         self.price = price

#     def get_info(self):
#         return f"{self.name} (Price: ${self.price})"

# class Electronics(Product):
#     def __init__(self, name, price, warranty):
#         super().__init__(name, price)
#         self.warranty = warranty

#     def get_info(self):
#         return f"Electronics: {self.name}, Price: ${self.price}, Warranty: {self.warranty} years"

# class Clothing(Product):
#     def __init__(self, name, price, size):
#         super().__init__(name, price)
#         self.size = size

#     def get_info(self):
#         return f"Clothing: {self.name}, Price: ${self.price}, Size: {self.size}" 

# # ------------------- User Class -------------------
# class User:
#     _id_iter = itertools.count(1)

#     def __init__(self, name, balance=0):
#         self.id = next(User._id_iter)
#         self.name = name
#         self.__balance = balance  # инкапсуляция

#     @property
#     def balance(self):
#         return self.__balance

#     @balance.setter
#     def balance(self, amount):
#         if amount < 0:
#             raise ValueError("Balance cannot be negative")
#         self.__balance = amount

#     def add_balance(self, amount):
#         if amount <= 0:
#             print("Amount must be positive")
#             return
#         self.__balance += amount
#         print(f"Balance updated. New balance: ${self.__balance}")

#     def buy(self, total_amount):
#         if self.__balance >= total_amount:
#             self.__balance -= total_amount
#             print(f"Purchase successful! Remaining balance: ${self.__balance}")
#             return True
#         else:
#             print("Not enough balance!")
#             return False

# # ------------------- Cart Class -------------------
# class Cart:
#     def __init__(self, user):
#         self.user = user
#         self.products = []

#     def add_product(self, product):
#         self.products.append(product)
#         print(f"Added {product.name} to cart")

#     def remove_product(self, product_id):
#         for p in self.products:
#             if p.id == product_id:
#                 self.products.remove(p)
#                 print(f"Removed {p.name} from cart")
#                 return
#         print("Product not found in cart")

#     def get_total_price(self):
#         return sum(p.price for p in self.products)

#     def show_cart(self):
#         if not self.products:
#             print("Cart is empty")
#             return
#         print("Cart:")
#         for p in self.products:
#             print(f"{p.get_info()}")
#         print(f"Total: ${self.get_total_price()}")

# # ------------------- Payment Classes -------------------
# class Payment(ABC):
#     @abstractmethod
#     def pay(self, amount):
#         pass

# class CardPayment(Payment):
#     def pay(self, amount):
#         print(f"Paid ${amount} using Card")

# class CryptoPayment(Payment):
#     def pay(self, amount):
#         print(f"Paid ${amount} using Cryptocurrency")

# # ------------------- Main Program -------------------

# def main():
#     # Create some products
#     products = [
#         Electronics("Laptop", 1200, 2),
#         Electronics("Headphones", 150, 1),
#         Clothing("T-Shirt", 25, "M"),
#         Clothing("Jeans", 50, "L"),
#         Electronics("Smartphone", 800, 3)
#     ]

#     print("Welcome to Online Shop!")
#     name = input("Enter your name to register: ")
#     user = User(name, balance=500)
#     cart = Cart(user)

#     while True:
#         print("\nMenu:")
#         print("1. Show products")
#         print("2. Add product to cart")
#         print("3. View cart")
#         print("4. Checkout")
#         print("5. Add balance")
#         print("6. Exit")

#         choice = input("Choose an option: ")

#         try:
#             if choice == '1':
#                 print("Available products:")
#                 for p in products:
#                     print(f"ID: {p.id}, {p.get_info()}")

#             elif choice == '2':
#                 prod_id = int(input("Enter product ID to add: "))
#                 found = next((p for p in products if p.id == prod_id), None)
#                 if found:
#                     cart.add_product(found)
#                 else:
#                     print("Product not found")

#             elif choice == '3':
#                 cart.show_cart()

#             elif choice == '4':
#                 total = cart.get_total_price()
#                 print(f"Total amount: ${total}")
#                 if total == 0:
#                     print("Cart is empty")
#                     continue

#                 print("Payment methods:")
#                 print("1. Card")
#                 print("2. Crypto")
#                 pay_choice = input("Choose payment method: ")

#                 if user.buy(total):
#                     if pay_choice == '1':
#                         payment = CardPayment()
#                     elif pay_choice == '2':
#                         payment = CryptoPayment()
#                     else:
#                         print("Invalid payment method")
#                         continue
#                     payment.pay(total)
#                     cart.products.clear()

#             elif choice == '5':
#                 amount = float(input("Enter amount to add: "))
#                 user.add_balance(amount)

#             elif choice == '6':
#                 print("Goodbye!")
#                 break

#             else:
#                 print("Invalid choice")

#         except Exception as e:
#             print(f"Error: {e}")

# if __name__ == "__main__":
#     main()







