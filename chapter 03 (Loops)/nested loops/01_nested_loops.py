for i in range(3):
    for j in range(2):
        print(i, j)


# Output 
# 0 0
# 0 1
# 1 0
# 1 1
# 2 0
# 2 1


# Then why this extra print() ?

# After inner loop finishes, we must move to next line.

# That empty print() does exactly that.

# It prints nothing
# but moves cursor to new line.


# end=" " → stay in same line
# print() → go to next line