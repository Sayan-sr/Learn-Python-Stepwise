# What is a lambda function?
# A lambda function is a small anonymous (unnamed) function written in one line. 

# Normal function:
def square(x):
    return x*x

print(square(5))  # 25

# Lambda version 
square = lambda x: x*x
print(square(5))  # 25


# Lambda Syntax: # lambda arguments: expression 

# Example: lambda x: x + 10

# Here: 
# lambda  keyword
# x       argument 
# x + 10  expression returned automatically

# Note: Lambda does not use return 



# Normal function vs lambda 

# Normal function: 
def add(a, b):
    return a + b

print(add(3, 4))

# Lambda version: 
add = lambda a, b: a + b
print(add(3, 4))



# Lambda without assigning 
# We can use lambda directly 

# Example: 
print((lambda x: x * 2)(5))    # Output: 10

# Explanation: 
# (lambda x: x * 2)(5) means 

# x = 5
# return 5 * 2



# Lambda with multiple arguments 
# Example 
multiply = lambda a, b: a * b
print(multiply(4, 6))   # Output: 24


# When Lambda is used in Real Python 

# Mostly used with functions like: 
# map()
# filter()
# sorted()

# Example: 

nums = [1, 2, 3, 4]
squares = list(map(lambda x: x*x, nums))
print(squares)   # Output: [1, 4, 9, 16]


# Limitation of lambda 

# Lambda can contain only one expression.

# Not allowed:

# multiple statements
# loops
# assignments

# So lambda is used for small simple functions only.


