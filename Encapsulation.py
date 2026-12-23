
# Wrapping data (variables) and methods into a single unit (class)
# is called Encapsulation.

class Student:
    def __init__(self, marks):
        self.__marks = marks

    # Getter
    def get_marks(self):
        return self.__marks

    # Setter
    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Invalid Marks")


s1 = Student(78)

print("Current Marks:", s1.get_marks())

s1.set_marks(90)
print("Updated Marks:", s1.get_marks())

s1.set_marks(150)

#O/P:
#Current Marks: 78
#Updated Marks: 90
#Invalid Marks
