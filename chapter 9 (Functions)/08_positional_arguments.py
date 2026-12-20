# Positional arguments are passed to a function in the same order as the parameters.


def student(name, age):
    print(name, age)

student("Sayan", 22)

# How Python matches them
# name  → "Sayan"
# age   → 22

# Because the position is same.



def multiply(a, b):
    print(a * b)

multiply(3, 5)

# Matching:

# a → 3
# b → 5

# Output: 15



# Important Rule: Order Matters 
# Example 

def info(name, city):
    print(name, city)

info("Kolkata", "Sayan")

# Output: Kolkata Sayan
# This is wrong logically because positions changed.