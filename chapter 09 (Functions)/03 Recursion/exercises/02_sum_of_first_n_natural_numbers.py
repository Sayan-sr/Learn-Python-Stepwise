# sum of first n natural numbers 

def sum_n(n):

    if n == 1:   # base case
        return 1
    
    elif n <= 0:  # edge case 
        return 0
    
    else:
        return n + sum_n(n-1)  # recursive call

print(sum_n(5))


# Step 1: Think Recursively

# Normal way:

# 1 + 2 + 3 + 4 + 5

# Recursive thinking:

# sum(5) = 5 + sum(4)
# sum(4) = 4 + sum(3)
# sum(3) = 3 + sum(2)
# sum(2) = 2 + sum(1)
# sum(1) = 1   ← base case


#  Step 2: Base Case
# if n == 1:
#     return 1


#  Step 3: Recursive Formula
# return n + sum(n-1)



# Another exercise 
def sum_numbers(n):

    if n == 1:
        return 1
    
    elif n <= 0:
        return 0
    
    else:
        return n + sum_numbers(n-1)

print(sum_numbers(6))