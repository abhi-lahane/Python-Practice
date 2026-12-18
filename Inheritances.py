# Parent Class
class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating.")

# Child Class (inherits from Animal)
class Dog(Animal):
    def bark(self):
        print(f"{self.name} says: Woof!")

# Creating an object of the Child Class
my_dog = Dog("Buddy")

my_dog.eat()   # Inherited from Animal
my_dog.bark()  # Defined in Dog
