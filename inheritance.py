class Parent:
    def display(self):
        print("This a is parent class")
        
class Child(Parent):
    def show(self):
        print("This a is child class")
        
c1 = Child()
c1.display()
c1.show()