# Single Inheritance 
# Single inheritance is a type of inheritance where one child class inherits from only one parent class. It promotes code reusability and establishes an "is-a" relationship. 

class Person:
    def greet(self):
        print("Hello")

class Student(Person):  # Student inherits all methods and attributes of Person. So even though Student doesn't have greet(), it can still use it.
    pass

s = Student()
s.greet()

# Output: Hello 


# Diagram
# Person
#    │
#    ▼
# Student

# One parent.
# One child.


# Real-Life Example
# Person
#    │
#    ▼
# Student

# Every student is a person.
# This is an is-a relationship.