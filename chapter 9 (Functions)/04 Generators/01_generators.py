# Python Generators 

# What are Generators? 
# Generators are functions that can pause and resume their execution 
# When a generator function is called, it returns a generator object, which is an iterator 

# A normal function gives everything at once
# A generator gives one thing at a time


# Real-Life Example

# Imagine:
# List = You order 10 dishes → all come at once
# Generator = You order tea → sip by sip


# Normal Function (Easy)
# def get_numbers():
#     return [1, 2, 3]

# print(get_numbers())

# Output:

# [1, 2, 3]

# Here Python creates the full list in memory


# Generator (Now understand slowly)
# def get_numbers():
#     yield 1
#     yield 2
#     yield 3

# This does NOT return a list
# It returns a generator object


# Step-by-step execution
# gen = get_numbers()

# print(next(gen))  # 1
# print(next(gen))  # 2
# print(next(gen))  # 3


# What is happening?

# First next(gen)

# function starts
# runs until yield 1
# pauses
# gives 1

# Second next(gen)

# continues from where it stopped
# gives 2

# Third next(gen)

# gives 3

# After that → finished ❌


# MOST IMPORTANT LINE

# yield = return + pause



# Best Way to Use (Don’t use next usually)
# def get_numbers():
#     yield 1
#     yield 2
#     yield 3

# for num in get_numbers():
#     print(num)

# Output:

# 1
# 2
# 3

# ✔ No next() needed
# ✔ Loop handles everything



# Now the REAL reason (why generators exist)

# List Problem
# nums = [i for i in range(100000000)]

# This can crash your system (too much memory)


# Generator Solution
# def nums():
#     for i in range(100000000):
#         yield i

# This is safe 
# Because it gives values one by one


# Shortcut (Generator Expression)
# gen = (i*i for i in range(5))

# for x in gen:
#     print(x)

# Output: 
# 0
# 1
# 4
# 9
# 16


# Simple Definition (remember this)
# Generator = function that gives values one by one using yield


def count_up_to(n):
    for i in range(1, n + 1):
        yield i

for num in count_up_to(5):
    print(num)