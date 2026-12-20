# Call one method from another method using self:

class Person:
    def __init__(self, name):
        self.name = name

    def greet(self):
        return "Hello " + self.name
    
    def welcome(self):
        message = self.greet()
        print(f"{message}, Welcome to my website.")

p1 = Person("Sayan")
p1.welcome()
