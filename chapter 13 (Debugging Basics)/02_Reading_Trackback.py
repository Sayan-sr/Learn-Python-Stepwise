# Reading Traceback
# This is VERY useful because real Python errors look like this:

# Traceback (most recent call last):
#   File "main.py", line 5, in <module>
#     print(10 / 0)

# ZeroDivisionError: division by zero


# What is Trackback ? 
# Trackback is the detailed error report shown by Python when an exception occurs.


# What trackback tells you ?
# ✔ where error happened
# ✔ line number
# ✔ type of error
# ✔ reason for error


# Example
# numbers = [1, 2, 3]
# print(numbers[5])

# Error
# Traceback (most recent call last):
#   File "main.py", line 3, in <module>
#     print(numbers[5])

# IndexError: list index out of range


# How to Read It ? 
# File "main.py"
# Error occurred in:
# main.py


# line 3
# Error is on line 3


# print(numbers[5])
# Exact problematic code


# IndexError
# Type of error


# list index out of range
# Actual reason


# Golden Rule
# Read traceback from bottom to top.
# Bottom line is usually the most important.


data = {"name": "Sayan"}
print(data["age"])

# Correct Error: KeyError 

# Why NOT NameError?
# NameError happens when:
# print(age)
# variable itself does not exist.

# But here:
# Variable data DOES exist ✅

# Problem is: key "age" does not exist inside dictionary ❌
# So Python raises: KeyError


# Important Understanding
# Situation	                    Error
# variable missing	            NameError
# dictionary key missing	    KeyError 


# Small Tip
# Whenever you see: dict["something"]
# and key may not exist,
# use: dict.get("something")

# Example
print(data.get("age"))
# Output: None 
# instead of crashing 


