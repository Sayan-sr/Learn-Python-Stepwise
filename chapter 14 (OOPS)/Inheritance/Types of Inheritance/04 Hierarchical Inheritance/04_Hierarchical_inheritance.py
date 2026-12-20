# Hierarchical Inheritance
# Hierarchical Inheritance is a type of inheritance where multiple child class inherit from the same parent class. 


# Diagram
    #     Animal
    #    /      \
    #   ▼        ▼
    # Dog      Cat


# Here:

# Animal is the parent.
# Dog is a child.
# Cat is another child.

# Both inherit from the same parent.


class Animal:
    def eat(self):
        print("Eating")

class Dog(Animal):
    def bark(self):
        print("Dog barks")

class Cat(Animal):
    def meow(self):
        print("Cat meows")


d = Dog()
c = Cat()

d.eat()
d.bark()

c.eat()
c.meow()

# Output: 
# Eating
# Dog barks
# Eating
# Cat meows


# Why does this work?

# Look at the hierarchy:

#         Animal
#        /      \
#       ▼        ▼
#     Dog      Cat

# Both Dog and Cat inherit from Animal.

# So both can use:
# eat()

# But each has its own method:

# Dog → bark()
# Cat → meow()