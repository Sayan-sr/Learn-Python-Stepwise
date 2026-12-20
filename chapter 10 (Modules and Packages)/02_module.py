# Importing Modules

# What does "import" mean ? 
# Import means bringing code from another module into your current file so that we can use it 


# Basic Syntax: import module_name

# Example 
import math
print(math.sqrt(16))

# Output: 4.0


# Different Ways to Import

# 1. import module
import math
print(math.sqrt(25))

# Output: 5.0

# Must use module.function
# clear and safe


# 2. import module as alias
import math as m
print(m.sqrt(25))

# Output: 5.0

# Short name
# cleaner code 


# 3. from module import function 
from math import sqrt
print(sqrt(25))

# Output: 5.0

# No need to write math. 
# Direct use 


# 4. from module import multiple
from math import sqrt, pi

print(sqrt(25))  # Output: 5.0
print(pi)       # output: 3.141592653589793



# 5. from module import * (Try to avoid it)
from math import *
print(sqrt(25))   # Output: 5.0

# Why avoid?
# Name conflicts
# Hard to debug
# Not clean code


# Real Example
# import random
# print(random.randint(1, 10))

#  Output:
# (random number between 1–10)


# Key Concept

# Import happens only once
# • Python loads module → stores it
# • Reuse without reloading


# One-line Memory: Import = reuse code from another file/module

# Mini Practice
from math import pi
print(pi * 2)

# Output: 
6.283185307179586
