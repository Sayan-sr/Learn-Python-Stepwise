# fibonacci sequence 

def fibonacci(n):

    if n == 0:          # base case
        return 0
    
    elif n == 1:        # base case        
        return 1
    
    else:
        return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(6))


# What is the Fibonacci Problem?

# We are trying to find a number in this sequence:

# 0, 1, 1, 2, 3, 5, 8, 13...
# 🧠 How is this sequence formed?

# Each number is:

# 👉 sum of previous two numbers

# 0, 1,
# 1  = 0 + 1
# 2  = 1 + 1
# 3  = 2 + 1
# 5  = 3 + 2
# 8  = 5 + 3


# 🎯 What does fibonacci(n) mean?

# 👉 It means:

# “Give me the nth Fibonacci number”

# 📌 Important values
# n	fibonacci(n)
# 0	       0
# 1	       1
# 2	       1
# 3	       2
# 4	       3
# 5	       5
# 6	       8


# 🔥 Core Idea (VERY IMPORTANT)

# 👉 To find any number:

# fib(n) = fib(n-1) + fib(n-2)

# Example:

# fib(6) = fib(5) + fib(4)
# 🧠 Now Think Like Recursion

# We don’t calculate everything manually.

# We say:

# fib(6)
# = fib(5) + fib(4)

# Now again:

# fib(5) = fib(4) + fib(3)
# fib(4) = fib(3) + fib(2)

# It keeps breaking down…

# 🔥 Until Base Case

# We already know:

# fib(0) = 0
# fib(1) = 1

# So recursion stops here.

# 🔍 Full Breakdown of fib(6)
# fib(6)
# = fib(5) + fib(4)

# = (fib(4)+fib(3)) + (fib(3)+fib(2))

# = ( (fib(3)+fib(2)) + fib(3) ) + (fib(3)+fib(2))

# ... continues until fib(1) and fib(0)


# 🧠 Simple Way to Think

# 👉 You don’t calculate everything yourself
# 👉 You just say:

# “I will calculate fib(n) using smaller problems”

# 🔁 Real-Life Analogy

# Imagine:

# 👉 You don’t know fib(6)
# 👉 But you know:

# If you can find fib(5)
# And fib(4)

# Then:

# fib(6) = fib(5) + fib(4)


# 🔥 Why Your Code Works

# Your code:

# if n == 0:
#     return 0
# elif n == 1:
#     return 1
# else:
#     return fibonacci(n-1) + fibonacci(n-2)

# Means:

# 👉 If small value → return directly
# 👉 Else → break into smaller problems

# 🧠 Final Understanding

# 👉 Recursion is like:

# Keep breaking problem → until easy (base case)
# Then combine results → to get final answer
