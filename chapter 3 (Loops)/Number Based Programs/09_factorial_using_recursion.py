# Recursion
# Recursion in Python is a programming technique where a function calls itself to solve a problem by breaking it down into smaller, simpler subproblems. 

def factorial(n):
    if n == 0 or n == 1:
        return 1
    
    else:
        return n * factorial(n-1)   

num = int(input("enter number: "))
print(f"Factorial of {num} is {factorial(num)}")