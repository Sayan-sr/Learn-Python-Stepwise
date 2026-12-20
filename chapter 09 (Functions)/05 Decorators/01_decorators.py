# Decorators :- A decorator is a function that modifies or extends the behavior of another function without changing its code.

# A decorator is a function that wraps another function to add extra behavior without modifying the original function code.


# You have this:

# def say_hello():
#     print("Hello")

#  When you call:
# say_hello()

#  Output:
# Hello


#  Now we want to ADD something

# We want:

# Before
# Hello
# After

# But we don’t want to edit say_hello().

#  Step 1: Create a new function
# def wrapper():
#     print("Before")
#     say_hello()
#     print("After")

#  If you call:

# wrapper()

# Output:

# Before
# Hello
# After


# ❗ Problem

#  wrapper is hardcoded to say_hello
#  Not reusable

#  Step 2: Make it reusable (this becomes decorator)
# def decorator(func):
#     def wrapper():
#         print("Before")
#         func()
#         print("After")
#     return wrapper

#  Now instead of calling say_hello directly, we pass it as func

#  Now THE MOST IMPORTANT LINE
# say_hello = decorator(say_hello)

# Let’s break this slowly.

#  Step-by-step what happens

# Step A:
# decorator(say_hello)

#  We send say_hello into decorator

# So inside:

# func = say_hello


# Step B:
# Decorator creates this function:

# def wrapper():
#     print("Before")
#     func()   # this is original say_hello
#     print("After")


# Step C:
# Decorator returns wrapper

# Step D: Assignment
# say_hello = decorator(say_hello)

#  becomes:

# say_hello = wrapper
#  THIS IS THE WHOLE CONFUSION POINT

#  Now:

# say_hello()

# does NOT call original function

#  It calls:

# wrapper()


#  Inside wrapper
# print("Before")
# func()   # original say_hello
# print("After")



#  FINAL FLOW
# You call → say_hello()

# But say_hello is now → wrapper()

# wrapper() runs:
#     print("Before")
#     call original say_hello
#     print("After")


#  SUPER SIMPLE ANALOGY
#  Think like this:

# Original function = raw Maggi 
# Decorator = adds masala 
# Wrapper = cooked Maggi 

#  After decoration:
# You don’t get raw Maggi anymore
# You always get cooked version



def decorator(func):
    def wrapper():
        print("Before")
        func()
        print("After")
    return wrapper

@decorator
def say_hello():
    print("Hello")

say_hello()