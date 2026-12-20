# Method with Logic (is_passed)

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def is_passed(self):
        if self.marks >= 40:
            print(f"{self.name}, has PASSED")
        else:
            print(f"{self.name}, has FAILED")


s1 = Student("Sayan", 85)
s2 = Student("Saiful", 35)

s1.is_passed()
s2.is_passed()