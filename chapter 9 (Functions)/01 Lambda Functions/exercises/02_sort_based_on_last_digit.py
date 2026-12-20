# sort based on last digit 

nums = [23, 45, 12, 37, 19]

sorted_nums = sorted(nums, key=lambda x: x%10)
print(sorted_nums)

# Rule to remember: 
# key = lambda x: something 
# means 
# sort using something, not the original value 



# One more exercise 
myNums = [101, 92, 33, 44]

sorted_numbers = sorted(myNums, key=lambda x: x % 10)
print(sorted_numbers)