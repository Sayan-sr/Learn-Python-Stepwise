# Set Private Property Value


class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age

    def get_age(self):
        return self.__age
    
    def set_age(self, age):
        if age <= 0:
            print("Invalid age")
            return
        self.__age = age


p1 = Person("Sayan", 22)
print(p1.get_age())

p1.set_age(24)
print(p1.get_age())