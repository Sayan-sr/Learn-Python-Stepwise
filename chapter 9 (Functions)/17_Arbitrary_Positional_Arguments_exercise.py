# Find the maximum 

def find_max(*nums):

    if len(nums) == 0:
        return None
    
    max_num = nums[0]
    for num in nums:
        if num > max_num:
            max_num = num
    return max_num

print(find_max(3, 7, 2, 9, 5))


# Another question
# Suppose we want to find out the sum of first n natural numbers using *args, then how to do that 
def sum_numbers(*nums):

    total = 0

    for num in nums:
        total += num

    return total

n = int(input("enter a number: "))
number = tuple(range(1, n+1))
print(sum_numbers(*number))

# Important New Thing You Just Saw

# This symbol:
# *
# has two roles in Python.

#  In function definition
# def func(*args)


# It collects arguments into a tuple.

#  In function call
# func(*data)

# It unpacks a list/tuple into arguments.

# Example:
# nums = (1,2,3)
# print(*nums)


# Output:  1 2 3

