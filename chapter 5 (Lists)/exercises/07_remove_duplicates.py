# Remove duplicates 

nums = [1, 2, 2, 3, 1]

updated_nums = []

for num in nums:
    if num not in updated_nums:
        updated_nums.append(num)

print(updated_nums)