class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age  # calls the setter below

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if value < 0:
            raise ValueError("Age cannot be negative")
        self._age = value


dog = Dog("Rex", 3)
print(dog.age)  # 3 (getter)
dog.age = 5     # calls setter
