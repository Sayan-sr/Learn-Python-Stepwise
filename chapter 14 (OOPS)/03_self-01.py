# Use self to access class properties:

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        print(f"Hello, my name is {self.name} and I am {self.age} years old.")

p1 = Person("Sayan", 22)
p1.greet()

# The self parameter is a reference to the current instance of the class.
# It is used to access properties and methods that belong to the class.

# The self parameter must be the first parameter of any method in the class.

# Without self, Python would not know which object's properties you want to access:

