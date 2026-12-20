# Class and Object 
# What is a Class ? 
# A Class is a blueprint or template used to create objects.

# Example: 
from pyclbr import Class


class Student: 
    pass

# Here: Student is a class 


# What is an Object ? 
# An object is an instance of a class 

# Example: 
class Student:
    pass

s1 = Student()

# Here: s1 is an object. 


# Real-Life Analogy
# Class
# Blueprint of a house.

# Object
# Actual house built from that blueprint.


# Example: 
class car:
    pass

c1 = car()
c2 = car()


# Identify:
# Item	            Type
# Car	            Class
# c1	            Object
# c2	            Object


# Imp Questions 
# Q. Can we create multiple objects from one class?
# Yes, a single class can be used to create multiple objects 

# Example: 
class Student: 
    pass

s1 = Student()
s2 = Student()
s3 = Student()

# Q: Does a class occupy memory?
# The class definition exists once, but memory for data is allocated when objects are created. 


# Example: 
s1 = Student()
s2 = Student()
# Each object gets its own memory. 


# Practice Question 1
# What will be the output? 
class Person:
    pass

p1 = Person()
print(type(p1))
# Output: <class '__main__.Person'>

# Step 1: 
# p1 = Person()
# creates an object of the Person class 

# step 2
# type(p1)
# asks: what is the type of p1 ? 

# Python replies: Person 
# because p1 is an object of the Person class 


# What does __main__ mean?
# Person → class name
# __main__ → current Python file being executed


# Interview Question 
# what will type(object) return ? 
# It returns the class / type of the Object

# Example: 
class Student:
    pass

s1 = Student()
print(type(s1))
# Output: <class '__main__.Student'>

# Practice Question 2
class Car:
    pass

c1 = Car()
c2 = Car()

print(type(c1))
print(type(c2))

# Questions: 
# 1. How many clases are there? 
# Answer: 1 class 

# 2. How many objects are there? 
# Answer: 2 Objects 
# Each Car() creates a new object. 

# 3. What will type(c1) and type(c2) return?
# Both objects were created from: Car()  

# Therefore:
# print(type(c1))
# print(type(c2))

# Output: 
# <class '__main__.Car'>
# <class '__main__.Car'>
# same output 


# A class is a blueprint or template that defines the properties and behaviors of an object, while an object is an instance of a class that represents a specific entity.