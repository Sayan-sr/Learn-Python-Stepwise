# What is Recursion? 

# Recursion = a function calling itself 

# But not just that - the important part is 
# A function calls itself until a condition is met 


# Most important rule 
# Every recursive function must have: 

# 1. Base Case (Stopping condition)
# 2. Recursive Case (A function calling itself inside its own body)


# what happens without base case ?
# def test():
#     print("Hello")
#     test()

# test()

# This will run infinite times -> crash (RecursionError)


# Proper structure of Recursion 
# def func():
#     if condition:
#         return  # base case
    
#     func()      # recursive call



# Example 1 :- Print numbers from 1 to 5 
def print_numbers(n):

    if n > 5:       # base case
        return
    
    print(n)
    print_numbers(n + 1)        # recursive call

print_numbers(1)

# Think of it like a chain of calls
# Step-by-step execution:
# Call 1:

# 1 > 5? ❌

# print(1)

# call → print_numbers(2)

# Call 2:
# print_numbers(2)

# 2 > 5? ❌

# print(2)

# call → print_numbers(3)

# Call 3:
# print_numbers(3)

# print(3)

# call → print_numbers(4)

# Call 4:
# print_numbers(4)

# print(4)

# call → print_numbers(5)

# Call 5:
# print_numbers(5)

# print(5)

# call → print_numbers(6)

# Call 6:
# print_numbers(6)

# 6 > 5 ✅ → STOP

# ✅ Final Output:
# 1
# 2
# 3
# 4
# 5
# 🔥 Important Observation

# 👉 Printing happens before recursive call

# So output is:

# 1 → 2 → 3 → 4 → 5
#     print_numbers(n + 1)

# print_numbers(1)



# Example 2: Factorial 

# Recursive idea: n! = n * (n-1)!

def factorial(n):

    if n == 1:
        return 1
    
    return n * factorial(n-1)

print(factorial(5))


# Step-by-step Execution

# Call 1:
# factorial(5)
# = 5 * factorial(4)

# Call 2:
# factorial(4)
# = 4 * factorial(3)

# Call 3:
# factorial(3)
# = 3 * factorial(2)

# Call 4:
# factorial(2)
# = 2 * factorial(1)

# Call 5 (BASE CASE):
# factorial(1)
# = 1


# 🔄 Now it starts returning back
# Back to Call 4:
# factorial(2) = 2 * 1 = 2

# Back to Call 3:
# factorial(3) = 3 * 2 = 6

# Back to Call 2:
# factorial(4) = 4 * 6 = 24

# Back to Call 1:
# factorial(5) = 5 * 24 = 120
# ✅ Final Output: 120


# KEY DIFFERENCE (VERY IMPORTANT)
# Type	            Behavior
# print_numbers:	prints while going forward
# factorial:	    calculates while coming back

#  Simple Visualization
# print_numbers:
# 1 → 2 → 3 → 4 → 5 → STOP

# factorial:
# Go down:
# 5 → 4 → 3 → 2 → 1

# Come back:
# 1 → 2 → 6 → 24 → 120


#  Golden Rule
#  If print() is before recursion → forward output
#  If calculation is after recursion → backward calculation





