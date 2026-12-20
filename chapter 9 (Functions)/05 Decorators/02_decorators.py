# usage of *args and **kwargs in decorators 

# Look at this function:

# def greet(name):
#     print("Hello", name)

# Works for ONE argument


# Now:

# def add(a, b):
#     print(a + b)

# Works for TWO arguments


# ❗ Problem:
# What if we don’t know how many arguments will come?


# *args (multiple positional arguments)
# *args allows a function to take any number of arguments

# Example
# def add(*args):
#     print(args)

# Call it:

# add(1, 2, 3)

# Output:

# (1, 2, 3)


#  Important

# args is a tuple

# def add(*args):
#     for num in args:
#         print(num)


# Simple Definition: *args = takes multiple values as a tuple



# **kwargs (keyword arguments)
# **kwargs allows named arguments

# Example
# def show(**kwargs):
#     print(kwargs)

# Call:

# show(name="Sayan", age=22)

#  Output:

# {'name': 'Sayan', 'age': 22}


#  Important

#  kwargs is a dictionary

# def show(**kwargs):
#     for key, value in kwargs.items():
#         print(key, value)


#  Simple Definition

# **kwargs = takes named arguments as a dictionary


# Why we use them in decorators?

# Now remember:
#  Decorator should work for ANY function

# maybe no argument
# maybe 1 argument
# maybe many arguments


# ❌ Without args/kwargs (problem)
# def decorator(func):
#     def wrapper():
#         func()
#     return wrapper

#  This only works for functions with NO arguments ❌


# With args/kwargs (solution)
# def decorator(func):
#     def wrapper(*args, **kwargs):
#         func(*args, **kwargs)
#     return wrapper

#  Works for ALL functions ✅


# Example

def decorator(func):
    def wrapper(*args, **kwargs):
        print("Before")
        func(*args, **kwargs)
        print("After")

    return wrapper

@decorator
def greet(name):
    print(f"Hello {name}")

greet("Sayan")

# Flow
# "Sayan" → goes into wrapper(*args)
# args = ("Sayan",)

# wrapper → calls func(*args)
# → greet("Sayan")
