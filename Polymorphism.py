#One method or function behaving differently in different situations is called Polymorphism.
# Same name, different behaviour

# 1. Method Overloading
# Python does not support traditional method overloading directly.
# We can achieve similar behaviour using default arguments.

class Calculator:

    def add(self, a, b, c=0):
        return a + b + c


cal = Calculator()

print("Method Overloading:")
print(cal.add(10, 20))
print(cal.add(10, 20, 30))


# 2. Method Overriding
# Child class redefines the parent class method.

class Animal:

    def sound(self):
        print("Animal makes sound")


class Dog(Animal):

    def sound(self):
        print("Dog barks")


class Cat(Animal):

    def sound(self):
        print("Cat meows")


print("\nMethod Overriding:")

d = Dog()
c = Cat()

d.sound()
c.sound()


# 3. Operator Overloading
# Same operator behaves differently for different objects.

class Number:

    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return self.value + other.value


print("\nOperator Overloading:")

n1 = Number(10)
n2 = Number(20)

print("Addition:", n1 + n2)
