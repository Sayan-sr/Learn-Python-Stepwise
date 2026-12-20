# nums = [1, 2, 2, 3, 3, 4, 5, 5]
# remove duplicates 

nums = [1, 2, 2, 3, 3, 4, 5, 5]
mySet = list(set(nums))
print(mySet)



# if the question says remove duplicates but keep the order then we have to solve it like this 

nums = [1, 2, 2, 3, 3, 4, 5, 5]

result = []

for num in nums:
    if num not in result:
        result.append(num)

print(result)