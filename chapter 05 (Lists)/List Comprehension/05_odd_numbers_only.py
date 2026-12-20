nums = [1, 2, 3, 4, 5, 6]

odds = [x for x in nums if x % 2 != 0]

print(odds)


# without comprehension 
odds = []

for x in nums:
    if x % 2 != 0:
        odds.append(x)

print(odds)