# nums = [1, 2, 3, 4, 5]

# Expected output:

# {1: 1, 2: 2, 3: 3, 4: 4, 5: 5}

# create this dictionary using dictionary comprehension

# Dictionary comprehension syntax: { key : value for variable in iterable }



nums = [1, 2, 3, 4, 5]

new_nums = {x: x for x in nums}

print(new_nums)


# without comprehension
new_numbers = {}

for num in nums:
    new_numbers[num] = num

print(new_numbers)