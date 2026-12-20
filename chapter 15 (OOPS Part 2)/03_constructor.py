# Constructor (__init__) and self 

# What is a Constructor ? 
# A Constructor is a special method that runs automatically when an object is created. 

# In Python, the constructor is: __init__()


# Example: 
from os import name


class Student:
    def __init__(self):
        print("Object Created")

s1 = Student()

# What Happened? 
# When Python sees: s1 = Student()

# it automatically calls:
# Student.__init__(s1)

# You don't call __init__() yourself.
# Python does it automatically. 


# Why Do We Use __init__()?
# To initialize object data 

# Example: 
class Person:
    def __init__(self, name):
        self.name = name

s1 = Student("Sayan")

# Now the object stores: name = "Sayan"


# What is self ? 
# self is a reference to the current object. 

# Example: 
class Student:
    def __init__(self, name):
        self.name = name

# When: 
# s1 = Student("Sayan")

# Python roughly does:
# Student.__init__(s1, "Sayan")

# So: 
# self = s1
# name = "Sayan"


# Important 
# self.name = name

# means: 
# s1.name = "Sayan"
# Store the value inside the object. 


# Why Do We Need self?
# Suppose: 
s1 = Student("Sayan")
s2 = Student("Disha")

# Python needs to know:
# Which object's data should be stored?
# self answers that question.


# Memory Picture
# For: 
# s1 = Student("Sayan")
# s2 = Student("Disha")

# Object 1:
# s1
#  └── name = Sayan

# Object 2:
# s2
#  └── name = Disha


# Each object has its own data.


# Very Common Interview Question 
# Q: Can we use another name instead of self?

# Example: 
class Student:
    def __init__(myobj, name):
        myobj.name = name

# Answer: Yes 
# Python doesn't require the name self. 
# But by convention, we always use: self


# Another Common Question
# Q: Is self a keyword?
# Answer: ❌ No

# self is not a keyword.
# It is just a naming convention.


# Interview-question. 
# Why doesn't one object's data overwrite another object's data? 
# Because each object has it's own separate memory and it's own separate instance variables. Even though the objects are crated from the same class, their data is stored independently. 


# What is __init__() in Python?
# __init__() is a special method in Python that is automatically called when an object is created. It is used to initialize the object's attributes with initial values.