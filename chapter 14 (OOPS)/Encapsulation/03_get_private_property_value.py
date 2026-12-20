# Get Private Property Value

class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age

    def get_age(self):
        return self.__age
    
p1 = Person("Sayan", 22)
print(p1.get_age())


# To access a private property, you can create a getter method