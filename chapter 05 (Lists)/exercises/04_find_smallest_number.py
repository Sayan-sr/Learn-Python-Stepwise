# Find the smallest number 

nums = [10, 85, 34, 7, 15, 11, 2, 9]

smallest_number = None

for num in nums:
    if smallest_number is None or num < smallest_number:
        smallest_number = num

print(smallest_number)