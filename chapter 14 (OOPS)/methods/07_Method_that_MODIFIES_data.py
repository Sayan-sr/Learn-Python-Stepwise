# Method that MODIFIES data

class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("deposited amount must be greater than zero")
            return
        self.balance += amount

    def show_balance(self):
        print("Current Balance:", self.balance)


acc = BankAccount(1000)
acc.deposit(-500)
acc.show_balance()


# What return does NOT do

# It does NOT stop the program
# It does NOT stop other method calls
# It does NOT prevent the next line from running

# What return DOES do

# Stops execution inside that method
# Prevents invalid logic inside the same method