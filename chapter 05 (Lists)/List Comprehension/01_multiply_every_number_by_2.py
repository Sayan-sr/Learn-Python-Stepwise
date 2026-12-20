# structure of List Comprehension: [ expression for variable in iterable ]
# Example: [x*2 for x in nums]


# multiply every number by 2 


nums = [1, 2, 3, 4]

new_nums = [x*2 for x in nums]

print(new_nums)


# without comprehension 
new_numbers = []

for x in nums:
    new_numbers.append(x*2)

print(new_numbers)