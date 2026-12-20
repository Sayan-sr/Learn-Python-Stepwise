# What is an Error? 
# An error is a problem in the program that causes it to stop or behave unexpectedly.


# Example:
# print(10 / 0)

# Output:
# ZeroDivisionError

# Why Error Handling is Important?
# Without handling:
# program crashes ❌

# With handling:
# program continues safely ✅


# Real-Life Example
# Suppose user enters: 0

# and your app does:
# 10 / 0
# App crashes ❌

# But using error handling:
# # show message safely 
# app keeps running 


# Types of Common Errors
# Error	                    Example
# ZeroDivisionError	         10/0
# NameError	            variable not defined
# TypeError	            wrong type operation
# ValueError	         invalid value
# IndexError	         invalid list index


# Important Difference
# Term	                    Meaning
# Syntax Error	        code written wrong
# Exception/Error	    runtime problem


# ❌ Syntax Error Example
# if True
#     print("Hello")

# Missing :


# Exception Example
# print(10 / 0)

# Syntax correct
# Runtime crash happens


# One-line memory: Exceptions are runtime errors that can be handled safely.


# Core Concept
# try-except
# This is the heart of error handling.

# Basic Example

from os import name


try:
    print(10 / 0)

except:
    print("Error occured")

# Output: Error occured


# How it works? 
# try
# Put risky code here 

# except 
# Runs if error occurs 


# Flow
# try runs
#    ↓
# error happens?
#    ↓
# YES → except runs
# NO  → except skipped


# Example without Error 
try:
    print(10 / 2)

except:
    print("Error occured")

# Output: 5.0
# except skipped because no error 


# Important rule: except only runs when an error occurs inside try 

# What happens internally?
# print(name)
# Python tries to find variable name 
# But: name does not exist ❌

# So: NameError occurs


# Then except runs
# except:
#     print("Variable not found")

# Output: Variable not found


# Flow
# try block starts
#    ↓
# error occurs
#    ↓
# Python jumps to except


# Next Important Concept 
# Catching Specific Errors 

# Instead of: 
# except:

# we can write:
# except NameError:

# Example:
try:
    print(name)

except NameError:
    print("NameError occured")


# Important:
# This:
# except:
# is broad / general 

# Professional code usually prefers:
# except ZeroDivisionError:
# except ValueError:
# etc. 


# Example: 
try:
    print(10 / 0)

except ZeroDivisionError:
    print("Cannot divide by zero")

# Output: Cannot divide by zero


# One-line Memory: Specific exceptions are better than using plain except

# Now do a Mini-Challenge 
try:
    num = int("abc")

except ValueError:
    print("Invalid number")

# Output: Invalid number

# What happens internally? 
# num = int("abc")

# Python tries to convert:
# "abc" → integer

# But:
# "abc" is not a valid number ❌

# So Python raises: ValueError


# Then this block runs
# except ValueError:
#     print("Invalid number")


# Final Output: Invalid number

# Important Concept: 
# int("123")   ✅
# int("abc")   ❌ ValueError


# Next Important Concept 
# Multiple Exceptions 
# Sometimes different errors may occur.

# Example:
try:
    num = int(input("enter number: "))
    print(10 / num)

except ValueError:
    print("Please enter valid number")

except ZeroDivisionError:
    print("Cannot divide by zero")


# What this handles ?
# Problem	                    Exception
# user enters "abc"	            ValueError
# user enters 0	            ZeroDivisionError

# Why important?
# Different errors need different handling 


# Flow
# Error type checked
#    ↓
# matching except runs

# Another Mini Challenge 
# What happens if user enters 0 ? 
try:
    num = int(input("enter number: "))
    print(100 / num)

except ValueError:
    print("Invalid Input")

except ZeroDivisionError:
    print("Zero not allowed")


# If the user enters 0, then:
# print(100 / num)

# becomes:
# print(100 / 0)
# which causes: ZeroDivisionError

# So this block runs: 
# except ZeroDivisionError:
#     print("Zero not allowed")

# Final Output: Zero not allowed


# Important Understanding
# Python checks exceptions one-by-one:

# ValueError?
# ❌ No

# ZeroDivisionError?
# ✅ Yes

# So matching except block runs.

# Key Concept: Multiple except blocks allow handling different errors separately.


# Next Important Concept: 
# finally Block
# This is very important for:
# file handling
# database connections
# cleanup tasks


# Example: 
try:
    print(10 / 0)

except ZeroDivisionError:
    print("Cannot divide by zero")

finally:
    print("Program Ended")


# Output
# Cannot divide by zero
# Program ended


# What is finally? 
# finally always runs whether an error occurs or not.


# Even if No Error: 
try:
    print(10 / 2)

except ZeroDivisionError:
    print("Cannot divide by zero")

finally:
    print("Done")

# Output: 
# 5.0
# Done 


# Why use finally?
# Usually for cleanup:
# close files
# close database
# release resources


# One-line Memory
# finally always executes no matter what happens.


# Another Mini Challenge 
try:
    print(name)

except NameError:
    print("Name Missing")

finally:
    print("Finished")

# Output: 
# Name missing
# Finished


# Step 1
# print(name)
# name not defined ❌

# So:
# NameError occurs

# Step 2
# Matching except runs:
# except NameError:
#     print("Name missing")

# Step 3
# Finally block runs ALWAYS:

# finally:
#     print("Finished")


# Important Real-World Usage
# file = open("data.txt")

# try:
#     data = file.read()

# finally:
#     file.close()


# Even if error occurs:
# file.close()
# still runs ✔


# Next Important Concept
# else with try except 

# Example:
try:
    print(10 / 2)

except ZeroDivisionError:
    print("cannot divided by zero")

else:
    print("No error occured")

# Output: 
# 5.0
# No error occurred


# What is else?
# else runs only if no exceptions occurs 

# Flow
# try runs
#    ↓
# error?
#    ↓
# NO → else runs
# YES → except runs


# Mini Challenge 
try:
    num = int("50")
    print(num)
    
except ValueError:
    print("Invalid")
    
else:
    print("Conversion Successful")
    
finally:
    print("Done")

# Output: 
# 50
# Conversion Successful
# Done


# Complete Structure 
# try:
    # risky code

# except:
    # handle error

# else:
    # runs if no error

# finally:
    # always runs


