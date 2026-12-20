# Find the largest number 

nums = [10, 200, 30, 40]

largest_number = None

for num in nums:
    if largest_number is None or num > largest_number:
        largest_number = num    

print(largest_number)