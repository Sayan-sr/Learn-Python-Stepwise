# What is Debugging? 
# Debugging is the process of finding and fixing errors (bugs) in a program.


# Simple Understanding
# If your code:

# crashes ❌
# gives wrong output ❌
# behaves unexpectedly ❌

# You investigate the problem.
# That process is called: Debugging


# What is a Bug? 
# A bug is an error / problem in a program 

# Example
# a = 10
# b = 0

# print(a / b)

# Bug: ZeroDivisionError


# Goal of Debugging

# Find:
# what failed
# where it failed
# why it failed


# Types of Bugs
# Type	                Example
# Syntax Bug	        missing :
# Runtime Bug	        division by zero
# Logical Bug	        wrong output


# Logical Bug Example
a = 10
b = 5

print(a - b)

# Program runs ✔
# But maybe you wanted: a + b
# Wrong logic = logical bug


# Reading Error Messages
# Example
# numbers = [1, 2, 3]
# print(numbers[5])

# Error: IndexError: list index out of range


# How to Read This
# IndexError
# Type of error

# list index out of range
# Reason
# You tried:
# numbers[5]
# But list has only:
# 0,1,2


# Golden Rule

# Read errors from bottom to top.
# Bottom line usually tells:
# actual error type
# actual reason


# Debugging Using print()
# Example
# a = 10
# b = 0

# print("Before Division")

# print(a / b)

# print("After Division")


# Output
# Before division
# ZeroDivisionError


# What did we learn?
# Error happens:

# after "Before division"
# before "After division"
# So bug location becomes clear.

# Why print() debugging is useful?
# You can print:

# variable values
# execution flow
# conditions


# Example
num = "10"
print(type(num))
# Helps detect type issues.


# Mini Challenge 
a = 10
b = 20

print(a - b)

# Suppose you actually wanted addition.

# This is a Logical Bug 

# Why it is a Logical Bug?
# Code:
# a = 10
# b = 20

# print(a - b)

# Program runs successfully ✔
# No syntax error ✔
# No runtime error ✔

# BUT:
# You wanted:
# a + b

# instead of:
# a - b

# So: logic is wrong ❌



# Final Understanding
# Bug Type	                Meaning
# Syntax Bug	        code written incorrectly
# Runtime Bug	        crashes during execution
# Logical Bug	        program runs but output is wrong


