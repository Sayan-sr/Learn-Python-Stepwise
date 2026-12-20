from abc import ABC, abstractmethod

class ATM(ABC):

    @abstractmethod
    def withdraw(self, amount):
        pass

class BankATM(ATM):
    def withdraw(self, amount):
        print(f"{amount} withdrawn successfully!")

atm = BankATM()
atm.withdraw(500)




# What is @abstractmethod?

# Suppose we write:
# from abc import ABC, abstractmethod

# class ATM(ABC):

#     @abstractmethod
#     def withdraw(self, amount):
#         pass

# Notice:
# withdraw()
# has no implementation.

# It only says:
# Every ATM must have a withdraw() method.
# But it doesn't say how.



# Why do we write pass?
# Consider:
# def withdraw(self, amount):
# This is invalid because Python expects an indented block after a function definition.
# pass is simply a placeholder:

# def withdraw(self, amount):
#     pass


# It tells Python:
# "There's no implementation here yet."
# For abstract methods, that's exactly what we want.