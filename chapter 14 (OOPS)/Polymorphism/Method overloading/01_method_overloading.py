# using default arguments 
class Calculator:
    def add(self, a, b=0, c=0):
        print(a + b + c)

obj = Calculator()

obj.add(5)
obj.add(5, 10)
obj.add(5, 10, 15)