from abc import ABC, abstractmethod

# 1. Абстракция + Инкапсуляция
class Employee(ABC):
    def __init__(self, name, salary):
        if not self.is_valid_name(name):
            raise ValueError("Имя должно содержать минимум 2 символа")
        
        self._name = name          # protected
        self.__salary = 0          # private
        self.set_salary(salary)    # используем setter

    # getter
    def get_salary(self):
        return self.__salary

    # setter с проверкой
    def set_salary(self, value):
        if value < 0:
            raise ValueError("Зарплата не может быть отрицательной")
        self.__salary = value

    # абстрактный метод
    @abstractmethod
    def work(self):
        pass

    # 6. classmethod
    @classmethod
    def create_from_string(cls, data_str):
        name, salary = data_str.split(",")
        return cls(name, float(salary))

    # staticmethod
    @staticmethod
    def is_valid_name(name):
        return len(name) >= 2

    # 7. магические методы
    def __str__(self):
        return f"{self._name} - {self.__salary}"

    def __len__(self):
        return len(self._name)

    def __eq__(self, other):
        if isinstance(other, Employee):
            return self.get_salary() == other.get_salary()
        return False


# 4. Миксины (множественное наследование)
class LoggerMixin:
    def log(self, message):
        print(f"[LOG]: {message}")


class BonusMixin:
    def add_bonus(self, amount):
        if amount < 0:
            raise ValueError("Бонус не может быть отрицательным")
        self.set_salary(self.get_salary() + amount)


# 3. Наследование
class Developer(Employee, LoggerMixin, BonusMixin):
    def work(self):
        print(f"{self._name}: Пишет код")


class Manager(Employee, LoggerMixin):
    def work(self):
        print(f"{self._name}: Управляет командой")




dev1 = Developer("Beka", 1000)
dev2 = Developer.create_from_string("Ali,1500")
mgr1 = Manager("Dana", 2000)

employees = [dev1, dev2, mgr1]

for emp in employees:
    emp.work()



# логирование
dev1.log("Начал работу")

# бонус
dev1.add_bonus(500)
print(dev1)

# магические методы
print(len(dev1))          # длина имени
print(dev1 == dev2)       # сравнение зарплат

# проверка setter
try:
    dev1.set_salary(-100)
except ValueError as e:
    print(e)