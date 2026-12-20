# move all zeroes to the end 

nums = [0, 1, 0, 3, 12]

result = []
zero_count = 0

for num in nums:
    if num != 0:
        result.append(num)
    
    else:
        zero_count += 1

for i in range(zero_count):
    result.append(0)

print(result)