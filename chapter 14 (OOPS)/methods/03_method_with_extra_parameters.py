# Method with EXTRA parameters

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def add_marks(self, extra):
        self.marks += extra

    def show_marks(self):
        return self.marks 
# Call:
s1 = Student("Sayan", 88)
s1.add_marks(10)
print(s1.show_marks())  # Output: 98


# Parameters passed to a method do NOT need self.
# Only data that belongs to the object needs self.


# Why this happens (simple logic)

# Inside a method, there are two kinds of variables:

# 1️. Object variables (belong to the object)
# Created using self.variable
# Stored inside the object
# Need self. to access


# 2️. Method parameters / local variables

# Passed to the method
# Live only during method execution
# NO self. needed


# What happens in memory
# s1 = Student("Sayan", 88)
# s1.add_marks(10)

# Internally:
# Student.add_marks(s1, 10)

# So:
# self → s1
# extra → 10 (temporary)

# After method ends:
# extra disappears
# self.marks stays updated





# Another example

class Calculator:
    def multiply(self, a, b):
        print(a * b)

c = Calculator()
c.multiply(5, 9)