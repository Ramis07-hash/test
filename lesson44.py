

class A:
    def method_a(self):
        print("A")

class B:
    def method_b(self):
        print("B")

class C(A, B):
    pass

obj = C()
obj.method_a()
obj.method_b()


class A:
    def __init__(self):
        print("A")
        super().__init__()

class B:
    def __init__(self):
        print("B")
        super().__init__()

class C(A, B):
    def __init__(self):
        print("C")
        super().__init__()

obj = C()
print(C.mro())

class MyClass:
    value = 0

    @classmethod
    def set_value(cls, v):
        cls.value = v

MyClass.set_value(5)
print(MyClass.value)


class Book:
    def __init__(self, title):
        self.title = title

    def __str__(self):
        return f"Book : {self.title}"

b = Book("Python")
print(b)

class User:

    @staticmethod
    def is_valid_email(email):
        return "@" in email

print(User.is_valid_email("test@gmail.com"))


class Car:
    count = 0

    def __init__(self, brand):
        self.brand = brand
        Car.count += 1

    def __str__(self):
        return f"Car : {self.brand}"

    @classmethod 
    def total_cars(cls):
        return cls.count

    @staticmethod
    def is_valid_brand(brand):
        return len(brand) > 2

c1 = Car("BMW")
c2 = Car("Audi")

print(c1)
print(c2)
print(Car.total_cars())
print(Car.is_valid_brand("Audi"))