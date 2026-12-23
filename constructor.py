#A constructor is a special method in a class that is automatically called when an object is created.
# 1. Default Constructor:
class Student():
    def __init__(self):
        print("Constructor called")

s1 = Student()
s2 = Student()

#O/P:
#Constructor called
#Constructor called

#2. Parameterized Constructor
class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

s = Student("Abhishek", 22)
s.display()

#O/P:
#Name: Abhishek
#Age: 22