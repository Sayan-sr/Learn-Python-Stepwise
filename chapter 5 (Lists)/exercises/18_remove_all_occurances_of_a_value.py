# Remove All Occurrences of a Value

nums = [1, 2, 3, 2, 4, 2, 5]
value = 2

result = []

for num in nums:
    if num != value:
        result.append(num)

print(result)