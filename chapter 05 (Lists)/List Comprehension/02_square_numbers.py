# square numbers 

nums = [1, 2, 3, 4]

squares = [x*x for x in nums]

print(squares)


# without comprehension 

squares = []

for x in nums:
    squares.append(x*x)

print(squares)