# find the squares 

nums = [1, 2, 3, 4]

squares = {x: x*x for x in nums}

print(squares)


# without comprehension 

squares = {}

for num in nums:
    squares[num] = num*num

print(squares)