# Multilevel Inheritance
# Multilevel Inheritance is a type of inheritance where a child class inherits from another child class, forming a chain. 


# Diagram
# Grandparent
#       │
#       ▼
#    Parent
#       │
#       ▼
#     Child


# Or using our example:
# Animal
#    │
#    ▼
# Mammal
#    │
#    ▼
#   Dog


# Here:

# Animal is the parent of Mammal.
# Mammal is the parent of Dog.
# Therefore, Dog indirectly inherits from Animal.


class Animal:
    def eat(self):
        print("eating")

class Mammal(Animal):
    def walk(self):
        print("walking")

class Dog(Mammal):
    def bark(self):
        print("barking")


d = Dog()

d.eat()
d.walk()
d.bark()

# Output: 
# Eating
# Walking
# Barking


# Why does this work?
# Let's trace it:

# Animal
#    │
#    ▼
# Mammal
#    │
#    ▼
#   Dog

# When we create:
# d = Dog()

# Dog gets:

# bark() from itself
# walk() from Mammal
# eat() from Animal

# So the child at the bottom can access methods from every class above it in the inheritance chain.


