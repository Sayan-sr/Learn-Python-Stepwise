# Protected Properties

class Person:
    def __init__(self, name, salary):
        self.name = name
        self._salary = salary   # Protected property

p1 = Person("Sayan", 50000)
print(p1.name)
print(p1._salary)     # Can access, but shouldn't



# Python also has a convention for protected properties using a single underscore _ prefix:


