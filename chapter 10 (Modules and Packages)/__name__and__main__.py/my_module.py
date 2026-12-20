


def add(a, b):
    return a + b


# print("This always runs!")

if __name__ == "__main__":
    print("This runs only when file is executed directly")



# what is __name__ = "__main__" ?
# __name__ == "__main__" is used to check whether a python file is being run directly or imported as a file.


# First understand __name__

#  Every Python file has a built-in variable:
# __name__


# Case 1: When you run a file directly
# python my_file.py

#  Inside that file:
# __name__ = "__main__"


# Case 2: When file is imported
# import my_file

#  Inside that file:
# __name__ = "my_file"


# Why do we use it ? 
# To control which code should run 


# Example
#  my_module.py
# def add(a, b):
#     return a + b

# print("This always runs")   # runs on import too ❌


# main.py
# import my_module

#  Output:

# This always runs

# ❌ Problem: unwanted execution



# Solution: Use __name__
# def add(a, b):
#     return a + b

# if __name__ == "__main__":
#     print("This runs only when file is executed directly")

#  Now behavior

#  Run directly:
# python my_module.py

#  Output:
# This runs only when file is executed directly


#  Import in another file:
# import my_module

#  Output:
# (nothing printed)
#  Clean behavior



# Real Use
# • Testing code
# • Debugging
# • Prevent unwanted execution
# • Writing reusable modules



# Simple Analogy

#  Think:

# "If I am the main file → run this code
# Else → don’t run"


# One-line Memory
# __name__ == "__main__" ensures code runs only when the file is executed directly


