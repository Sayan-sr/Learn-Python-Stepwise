# using variable-length arguments 

class Calculator:
    def add(self, *args):
        print(args)


obj = Calculator()

obj.add(5)
obj.add(5, 10)
obj.add(5, 10, 15)
obj.add(5, 10, 15, 20)