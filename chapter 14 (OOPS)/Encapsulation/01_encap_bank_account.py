# Access private data using methods

class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount < 0:
            print("Amount must be greater than zero")
            return
        self.__balance += amount

    def get_balance(self):
        return self.__balance

acc = BankAccount(1000)
acc.deposit(-500)
print(acc.get_balance())


# What is actually happening behind __balance?

# Python mangles the name internally:

# self.__balance
# ↓
# self._BankAccount__balance
# That’s why it can’t be accessed directly.


# Name Mangling
# Name mangling is how Python implements private properties and methods.

# When you use double underscores __, Python automatically renames it internally by adding _ClassName in front.


# The core idea of Encapsulation
# Encapsulation has two rules:
# Data should not be accessed directly
# Data should be accessed/modified through methods



# Getter

# Method used to read private data:

# def get_balance(self):
#     return self.__balance

# Setter

# Method used to modify private data:

# def deposit(self, amount):
#     self.__balance += amount



# Real-life analogy 

# Data → money in locker
# Method → bank clerk
# You never touch the locker
# You ask the clerk

# That is encapsulation.