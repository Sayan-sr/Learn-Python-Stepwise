# BankAccount Example 

class Student:
    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
        else:
            print("Insufficient balance!")

    def show_balance(self):
        print("Current Balance:", self.balance)


# Call:
s1 = Student(1000)
s1.withdraw(500)
s1.show_balance()  # Output: 500

# Method needs external input (amount)
# Also works on object data (self.balance)


# Golden Rule
# self = WHO is calling
# other parameters = WHAT to do


