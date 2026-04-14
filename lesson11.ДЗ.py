class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Пополнение: +{amount}. Баланс: {self.balance}")
        else:
            print("Сумма должна быть положительной")

    def withdraw(self, amount):
        if amount > 0:
            if amount <= self.balance:
                self.balance -= amount
                print(f"Снятие: -{amount}. Баланс: {self.balance}")
            else:
                print("Недостаточно средств")
        else:
            print("Сумма должна быть положительной")

acc = BankAccount("Айбек", 4000)

acc.deposit(500)
acc.withdraw(300)
acc.withdraw(1500)