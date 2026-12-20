# structure: [expression for variable in iterable if condition]

# List Comprehension with condition 

# Take only even numbers 

nums = [1, 2, 3, 4, 5, 6]

evens = [x for x in nums if x % 2 == 0]

print(evens)


# without Comprehension
evens = []

for x in nums:
    if x % 2 == 0:
        evens.append(x)

print(evens)