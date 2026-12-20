# Keyword-Only Arguments

# A keyword-only argument means:
# You must pass the value using the parameter name, you cannot pass it by position.


# Python uses this symbol: *
# Everything after * becomes keyword-only.

# Basic Example
def student(*, name, age):
    print(name, age)

student(name="Sayan", age=22)

# Here:
# name → keyword-only
# age  → keyword-only

# So we must write:

# name="Sayan"
# age=22

#  What Is NOT Allowed
# student("Sayan", 22)

# Error:
# TypeError: student() takes 0 positional arguments but 2 were given

# Because keyword-only arguments cannot use position


#Mixed Example
def introduce(name, *, city):
    print(name, city)

introduce("Sayan", city="Kolkata")

# Matching:
# name → positional
# city → keyword-only

# Output: Sayan Kolkata

#  This Will Cause Error
# introduce("Sayan", "Kolkata")

# Error because:
# city must be keyword argument

# Correct way: introduce("Sayan", city="Kolkata")



# Another example 
def details(name, age, *, city, course):
    print(name, age, city, course)

details("Sayan", 22, city="Kolkata", course="Python")

# Matching:
# name   → positional
# age    → positional
# city   → keyword-only
# course → keyword-only


# Output: Sayan 22 Kolkata Python

#  Visual Understanding
# def func(a, b, *, c, d)

# a, b → positional or keyword
# c, d → keyword-only

# Allowed:
# func(1, 2, c=3, d=4)
# func(a=1, b=2, c=3, d=4)

# Not allowed:
# func(1, 2, 3, 4)

