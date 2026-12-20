# positional only arguments exercise 

def multiply(a, b, /):
    print(a * b)

multiply(4, 5)


# What is happening here

# The / means:

# a and b are positional-only arguments

# So Python expects values only by position.

# Mapping:

# a → 4
# b → 5

# Output:

# 20

#  Works perfectly.

# What would cause an error

# If you try this:

# multiply(a=4, b=5)

# Python will give an error because:

# a and b cannot be passed as keywords

# They must be positional.

# Quick Visualization
# def func(a, b, /)

# a → positional only
# b → positional only

# Allowed:

# func(1, 2)

# Not allowed:

# func(a=1, b=2)