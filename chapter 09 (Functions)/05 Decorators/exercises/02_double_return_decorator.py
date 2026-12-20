# Double Return Decorator
# Task
# @double
# def add(a, b):
#     return a + b

# Expected:

# (2 + 3) → 5 → 10

# Hint
# Call function → store result
# Multiply result by 2
# Return it

def double(func):
    def wrapper(*args, **kwargs):
        print("Result is ongoing")
        result = func(*args, **kwargs)
        print("Final result")
        return result * 2
    return wrapper

@double
def add(a, b):
    return a + b

print(add(2, 3))


# But here is a small problem in this code 
#  decorator assumes:
#  function returns a number

# If function returns string/list → it may behave differently

# Example:

# return result * 2
# number → multiplication ✅
# string → repeat  ("hi" * 2 = "hihi")

# so to avoid this problem we can write the code like this 

def double(func):
    def wrapper(*args, **kwargs):
        results = func(*args, **kwargs)

        if isinstance(results, (int, float)):
            return results * 2
        
        else:
            print("Warning: Not a Number")
            return results
        
    return wrapper
        

@double
def add(a, b):
    return a + b

print(add(2, 3))

# @double
# def test():
#     return [1, 2]

# print(test())


# Important Note :

# If you ever see:

# TypeError: 'NoneType' object is not callable

# Check:

# Did you forget return wrapper?
# Did your function return something?