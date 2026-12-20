# pdb (Python Debugger)
# pdb is Python's built-in debugger used to pause and inspect code execution step by step 

# Example 
import pdb

a = 10
b = 0

pdb.set_trace()
print(a / b)

# What happens?
# Program pauses at:
# pdb.set_trace()

# You can inspect:
# variable values
# execution flow


# One-line memory 
# pdb allows step-by-step debugging in Python 