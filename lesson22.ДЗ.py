# 1. Первая задача

# Базовый класс
class Character:
    def __init__(self, name, health):
        self.name = name
        self.health = health

    def attack(self):
        print("Персонаж атакует")

    def info(self):
        print(f"Имя: {self.name}, Здоровье: {self.health}")


# Наследник (Воин)
class Warrior(Character):
    def attack(self):
        print(f"{self.name} атакует мечом!")


# Наследник (Маг)
class Mage(Character):
    def attack(self):
        print(f"{self.name} использует магию для атаки!")


# Создание объектов
hero1 = Warrior("Артур", 120)
hero2 = Mage("Мерлин", 80)


# Вызов методов
hero1.info()
hero1.attack()

print("------")

hero2.info()
hero2.attack()











# 2. Вторая задача

# Базовый класс
class Character:
    def __init__(self, name, health):
        self.name = name
        self.health = health

    def attack(self):
        print("Персонаж атакует")

    def info(self):
        print(f"Имя: {self.name}, Здоровье: {self.health}")


# Воин
class Warrior(Character):
    def __init__(self, name, health, strength):
        super().__init__(name, health)
        self.strength = strength

    def attack(self):
        print(f"Воин наносит удар мечом с силой {self.strength}")


# Маг
class Mage(Character):
    def __init__(self, name, health, mana):
        super().__init__(name, health)
        self.mana = mana

    def attack(self):
        print(f"Маг использует заклинание, тратя {self.mana} маны")


# Лучник
class Archer(Character):
    def __init__(self, name, health, arrows):
        super().__init__(name, health)
        self.arrows = arrows

    def attack(self):
        print(f"Лучник стреляет стрелой. Осталось стрел: {self.arrows}")


# Создание списка персонажей
characters = [
    Warrior("Артур", 120, 50),
    Mage("Мерлин", 80, 100),
    Archer("Робин", 90, 30)
]


# Полиморфизм
for char in characters:
    char.attack()











# 3. Третья задача

# Базовый класс
class Character:
    def __init__(self, name, health):
        self.name = name
        self.health = health

    def attack(self):
        print("Персонаж атакует")

    def info(self):
        print(f"Имя: {self.name}, Здоровье: {self.health}")

    def take_damage(self, damage):
        self.health -= damage
        print(f"{self.name} получил {damage} урона. Осталось здоровья: {self.health}")
        
        if self.health <= 0:
            print("Персонаж погиб")


# Воин
class Warrior(Character):
    def __init__(self, name, health, strength):
        super().__init__(name, health)
        self.strength = strength

    def attack(self):
        print(f"Воин наносит удар мечом с силой {self.strength}")


# Маг
class Mage(Character):
    def __init__(self, name, health, mana):
        super().__init__(name, health)
        self.mana = mana

    def attack(self):
        print(f"Маг использует заклинание, тратя {self.mana} маны")


# Лучник
class Archer(Character):
    def __init__(self, name, health, arrows):
        super().__init__(name, health)
        self.arrows = arrows

    def attack(self):
        print(f"Лучник стреляет стрелой. Осталось стрел: {self.arrows}")


# Создание персонажей
characters = [
    Warrior("Артур", 120, 50),
    Mage("Мерлин", 80, 100),
    Archer("Робин", 90, 30)
]


# Полиморфизм
for char in characters:
    char.attack()


print("------ Урон ------")

# Пример получения урона
characters[0].take_damage(50)
characters[1].take_damage(90)
characters[2].take_damage(100)












# 4. Четвёртая задача

# Базовый класс
class Character:
    def __init__(self, name, health):
        self.name = name
        self.health = health

    def attack(self, target):
        print(f"{self.name} атакует {target.name}")
        target.take_damage(10)  # стандартный урон

    def take_damage(self, damage):
        self.health -= damage
        print(f"{self.name} получил {damage} урона. Осталось здоровья: {self.health}")
        
        if self.health <= 0:
            print(f"{self.name} погиб")


# Воин
class Warrior(Character):
    def __init__(self, name, health, strength):
        super().__init__(name, health)
        self.strength = strength

    def attack(self, target):
        damage = self.strength
        print(f"Воин {self.name} бьет мечом {target.name} на {damage} урона")
        target.take_damage(damage)


# Маг
class Mage(Character):
    def __init__(self, name, health, mana):
        super().__init__(name, health)
        self.mana = mana

    def attack(self, target):
        damage = self.mana // 2
        print(f"Маг {self.name} атакует {target.name} заклинанием на {damage} урона")
        target.take_damage(damage)


# Лучник
class Archer(Character):
    def __init__(self, name, health, arrows):
        super().__init__(name, health)
        self.arrows = arrows

    def attack(self, target):
        if self.arrows > 0:
            damage = 15
            self.arrows -= 1
            print(f"Лучник {self.name} стреляет в {target.name} на {damage} урона. Стрел осталось: {self.arrows}")
            target.take_damage(damage)
        else:
            print(f"{self.name} не может атаковать — нет стрел!")


# Создаем персонажей
warrior = Warrior("Артур", 120, 40)
mage = Mage("Мерлин", 80, 100)
archer = Archer("Робин", 90, 3)


# БОЙ
print("=== БОЙ ===")

warrior.attack(mage)
mage.attack(warrior)
archer.attack(warrior)
archer.attack(mage)
archer.attack(mage)
archer.attack(mage)  # стрелы закончатся












# 5. Пятая задача

from abc import ABC, abstractmethod

# Абстрактный базовый класс
class Character(ABC):
    def __init__(self, name, health):
        self.name = name
        self.health = health

    @abstractmethod
    def attack(self, target):
        pass  # наследники обязаны реализовать

    def take_damage(self, damage):
        self.health -= damage
        print(f"{self.name} получил {damage} урона. Осталось здоровья: {self.health}")
        if self.health <= 0:
            print(f"{self.name} погиб")


# Воин
class Warrior(Character):
    def __init__(self, name, health, strength):
        super().__init__(name, health)
        self.strength = strength

    def attack(self, target):
        damage = self.strength
        print(f"Воин {self.name} бьет {target.name} на {damage} урона")
        target.take_damage(damage)


# Маг
class Mage(Character):
    def __init__(self, name, health, mana):
        super().__init__(name, health)
        self.mana = mana

    def attack(self, target):
        damage = self.mana // 2
        print(f"Маг {self.name} атакует {target.name} на {damage} урона")
        target.take_damage(damage)


# Лучник
class Archer(Character):
    def __init__(self, name, health, arrows):
        super().__init__(name, health)
        self.arrows = arrows

    def attack(self, target):
        if self.arrows > 0:
            damage = 15
            self.arrows -= 1
            print(f"Лучник {self.name} стреляет в {target.name} на {damage} урона. Стрел осталось: {self.arrows}")
            target.take_damage(damage)
        else:
            print(f"{self.name} не может атаковать — нет стрел!")


# Пример боя
warrior = Warrior("Артур", 120, 40)
mage = Mage("Мерлин", 80, 100)
archer = Archer("Робин", 90, 3)

# Список персонажей (полиморфизм)
characters = [warrior, mage, archer]

# Каждый атакует другого (демо)
print("=== Бой ===")
characters[0].attack(characters[1])  # Воин атакует Мага
characters[1].attack(characters[0])  # Маг атакует Воина
characters[2].attack(characters[0])  # Лучник атакует Воина
characters[2].attack(characters[1])  # Лучник атакует Мага    


