# class BankAccount:

#     def __init__(self,balance):
#         self .__balance = balance 

#     def deposit(self,amanat):
#         if amount > 0:
#             self.__balance += amount

#     def withdraw(self, amount):
#         if amount <= self.__balance:
#             self.__balance -= amount      

#     def get_balance(self):
#         return f"{self.__balance}"


# acc = BankAccount(1000)
# print(acc.get_balance())
# acc.withdraw(400)
# print(acc.get_balance())
# acc.deposit(300)
# print(acc.get_balance())







# class BancAccount:
#     def __init__(self, balance):
#         self.__balance =  balance

#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance += amount

#     def withdraw(self, amoutn):
#         if amoutn <= self.__balance:
#             self.__balance -= amoutn

#     def get_balance(self):
#         return f"{self.__balance}"

# acc = BancAccount(1000)
# print(acc.get_balance())        
# acc.withdraw(500)
# print(acc.get_balance())        
# acc.deposit(1000)
# print(acc.get_balance())









# class User:
#     def __init__(self, username, password, age):
#         self.username = username
#         self._age = age
#         self.__password = password

#     @property
#     def password(self):
#         return "нельзя посмотреть пароль!"

#     @password.setter
#     def password(self, new_password):
#         if len(new_password) < 6:
#             print("Слишком короткий пароль!")

#         self.__password = new_password

#     def check_paswsword(self, password):
#         return self.__password == password
    
#     @property
#     def age(self):
#         return self._age

#     @age.setter
#     def age(self, age):
#         if age < 0:
#             print("Возраст не должен быть отрицательным!")
#         self._age = age

# user = User("bob", "12345678", 19)

# print(user.username)
# print(user.password)
# user.password = "qwertyu"
# print(user.check_paswsword("qwertyu"))
# user.age = 20
# print(user.age)






from abc import ABC, abstractmethod 

class AuthSystem(ABC):

    @abstractmethod 

    def pay(self, username,password):
        pass


class EmailAuth(AuthSystem):

    def pay(self, username,password):
        return f"Pay card : {username,password}"

class GoogleAuth(AuthSystem):
    def pay(self, username,password):
        return f"Crypto pay : {username,password}"



class TelegramAuth(AuthSystem):
    def pay(self, username,password):
        return f"Crypto pay : {username,password}"



print(EmailAuth())
print(GoogleAuth())
print(TelegramAuth())



