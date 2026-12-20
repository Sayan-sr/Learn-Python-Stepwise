#     *
#    ***
#   *****
#  *******
# *********
#  *******
#   *****
#    ***
#     *

rows = 5

for i in range(rows):
    for j in range(rows-i-1):
        print(" ", end="")
    for k in range(2*i+1):
        print("*", end="")
    print()

for i in range(1, rows):
    for j in range(i):
        print(" ", end="")
    for k in range(2 * (rows-i) - 1):
        print("*", end="")
    print()


# To print the full diamond pattern, I divided the problem into two parts — the upper pyramid and the lower inverted pyramid.

# In the upper part, spaces decrease and stars increase in each row.
# In the lower part, spaces increase and stars decrease.

# I used the formula 2*i + 1 to generate odd numbers for stars in the upper pyramid, because pyramid patterns follow odd numbers like 1, 3, 5, 7...

# For the lower part, I used 2*(rows-i)-1 to decrease the star count symmetrically.

# This ensures the pattern remains centered and symmetric.
