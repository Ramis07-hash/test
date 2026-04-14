from abc import ABC, abstractmethod

class BankAccount(ABC):
    def __init__(self, owner, currency, balance=0):
        self.owner = owner
        self._currency = currency
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("Баланс отрицательный болбойт!")
        self.__balance = value

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Сумма 0дон чоң болуш керек!")
        self.balance += amount

    def withdraw(self, amount):
        if not self.can_withdraw(amount):
            raise ValueError("Акча жетишсиз!")
        self.balance -= amount

    @abstractmethod
    def can_withdraw(self, amount):
        pass


class SimpleBankAccount(BankAccount):
    def can_withdraw(self, amount):
        return amount <= self.balance


# Текшерүү
acc = SimpleBankAccount("Aibek", "KGS", 1000)

acc.deposit(500)
print(acc.balance)

acc.withdraw(300)
print(acc.balance)