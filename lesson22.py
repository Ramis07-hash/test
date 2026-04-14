# class Animal:
#     def speek(self):
#         print("Животное издает звук")

# class Dog(Animal):
#     pass

# dog = Dog()
# dog.speek()  



# class Developer(Employee):
#     def__init__(self,name,solary,language):
#     super().__init__(name,solary)
#     se
    























#     class Dog:
#         def speek(self):
#             return "May May"

#     animals = [Dog(), Cat()]

#     for animal in animals:
#         print(animal.speek())


        

# class shape:
#     def area(self):
#         print("класы"):

        
#     class Ci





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