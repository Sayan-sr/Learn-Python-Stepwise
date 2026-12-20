# Positional-only arguments 

# A positional-only argument means:

#  The argument must be passed by position
#  You cannot use keyword arguments

# To specify positional-only arguments, add , / after the arguments:

# Python uses a special symbol: /

# Anything before / is positional-only.


# basic example 
def add(a, b, /):
    print(a + b)

add(3, 5)  # Output: 8
# This works because we used positions 

# What Is NOT Allowed
# add(a=3, b=5)

# Python will give error:
# TypeError: positional-only arguments passed as keyword arguments

# Because a and b are positional-only.


# Example with mixed arguments 
def students(name, age, /, city):
    print(name, age, city)

students("Sayan", 22, city="Kolkata")

# Matching:
# name → positional only
# age  → positional only
# city → normal argument

# So this works.

# This Will Cause Error
# student(name="Sayan", age=22, city="Kolkata")

# Error because: name and age are positional-only.


# Visual Understanding
# def func(a, b, /, c, d)

# a, b  → positional only
# c, d  → normal arguments

# Allowed:
# func(1, 2, 3, 4)
# func(1, 2, c=3, d=4)

# Not allowed:
# func(a=1, b=2, c=3, d=4)