# ATM Withdrawal Validation
# Input amount:

# Must be multiple of 100

# Must be ≤ balance (assume balance = 10,000)
# Print valid or invalid transaction.

balance = 10000
amount = int(input("enter amount: "))

if amount % 100 == 0 and amount <= balance:
    print("Valid Transaction")

else:
    print("Invalid Transaction")


# if amount <= 0:
#     print("Invalid amount")

# elif amount % 100 != 0:
#     print("Amount must be multiple of 100")

# elif amount > balance:
#     print("Insufficient balance")

# else:
#     print("Please collect your cash")