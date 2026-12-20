class Student:
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

s1 = Student("Rahul", 22, 90)
s2 = Student("Neha", 21, 87)

print(s1.name, s1.age, s1.marks)
print(s2.name, s2.age, s2.marks)

# print(s1)    # <__main__.Student object at 0x000002028316E7D0>


# self is a reference to the object that is currently using the class.


# What is __init__?

# It is a special method
# It runs automatically when an object is created
# Used to initialize data

# Think like:
# “When a new object is born, give it data



# a method works on the object’s data
# Object’s data = variables stored inside the object
# From __init__:

# self.name = name
# self.age = age
# self.marks = marks
# This data lives inside the object:

# s1 → name = Rahul, age = 20, marks = 85
# s2 → name = Neha,  age = 21, marks = 91

#  “Works on object’s data” means…
# The method:
# reads object data
# prints object data
# modifies object data
# returns result based on object data