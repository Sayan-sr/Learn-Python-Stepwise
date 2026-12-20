# method with only self 

class Student:
    def __init__(self, name):
        self.name = name

    def greet(self):
        print(f"Hello, {self.name}")

s1 = Student("Sayan")
s1.greet()

# Output: Hello, Sayan

# Here:
# No extra input needed
# Method uses existing object data