# Print numbers from 5 to 1 

def print_numbers(n):

    if n < 1:       # base case
        return 
    
    print(n)
    print_numbers(n-1)      # recursive call

print_numbers(5)


#  Look carefully at your function
# def print_numbers(n):

# This is the function name.

# Now inside:

# print_numbers(n-1)

#  SAME NAME is being used again

# That’s the key point.

#  Important Understanding

# When you write:

# print_numbers(5)

#  This is the first call (from outside)

# But inside the function:

# print_numbers(n-1)

#  The function is calling itself again

#  Step-by-step what actually happens
# First call:
# print_numbers(5)

# print 5

# calls → print_numbers(4)

# Second call:
# print_numbers(4)

# print 4

# calls → print_numbers(3)

# Third call:
# print_numbers(3)

# print 3

# calls → print_numbers(2)

# Fourth call:
# print_numbers(2)

# print 2

# calls → print_numbers(1)

# Fifth call:
# print_numbers(1)

# print 1

# calls → print_numbers(0)

# Sixth call (base case):
# print_numbers(0)

# 0 < 1 → STOP

#  Key Realization

#  print_numbers(5) starts the process
#  But after that, every call is coming from:

# print_numbers(n-1)

# So:

# 5 → 4 → 3 → 2 → 1 → 0
#  Simple Way to Think

#  Imagine:

# print_numbers(5)
#     ↓
# print_numbers(4)
#     ↓
# print_numbers(3)
#     ↓
# print_numbers(2)
#     ↓
# print_numbers(1)
#     ↓
# print_numbers(0)

# Each one is a new function call created by itself

#  Final Understanding

# Line	                    Type
# print_numbers(5)	        initial call
# print_numbers(n-1)	    recursive call

#  Recursive call = function calling itself again and again with a smaller problem

#  One Line Definition (Remember This)

# Recursion = solving a problem by reducing it into smaller versions of itself.