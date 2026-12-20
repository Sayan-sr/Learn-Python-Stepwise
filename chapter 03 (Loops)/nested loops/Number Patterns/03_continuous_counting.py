# Continuous counting
# 1 2 3
# 4 5 6
# 7 8 9


num = 1

for i in range(3):
    for j in range(3):
        print(num, end=" ")
        num+= 1
    print()

# Why did you take num outside the loop?
# Answer: Because if we put it inside, it will reset every row.

# Start
# num = 1

# Outer loop → i = 0 (Row 1)

# Inner loop runs 3 times.

# j = 0

# print(num) → print 1
# num becomes → 2

# j = 1

# print(num) → print 2
# num becomes → 3

# j = 2

# print(num) → print 3
# num becomes → 4

# Inner loop finished.

# print() → move to next line.

# Output so far:

# 1 2 3

# Outer loop → i = 1 (Row 2)

# num is now 4.

# j = 0

# print 4
# num → 5

# j = 1

# print 5
# num → 6

# j = 2

# print 6
# num → 7

# Move to next line.

# Output:

# 1 2 3
# 4 5 6

# Outer loop → i = 2 (Row 3)

# num is now 7.

# j = 0

# print 7
# num → 8

# j = 1

# print 8
# num → 9

# j = 2

# print 9
# num → 10

# Move to next line.

# Final Output
# 1 2 3
# 4 5 6
# 7 8 9
