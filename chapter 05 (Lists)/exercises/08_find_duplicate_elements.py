# Find duplicate elements 

nums = [100, 300, 200, 300, 300, 500, 600]

seen = []
printed = []

for num in nums:
    if num in seen:
        if num not in printed:
            print(num)
            printed.append(num)

    else:
        seen.append(num)