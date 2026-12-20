# The self parameter links the method to the specific object:

class Person:
    def __init__(self, name):
        self.name = name

    def printname(self):
        print(self.name)

p1 = Person("Sayan")
p2 = Person("Suman")

p1.printname()
p2.printname()

