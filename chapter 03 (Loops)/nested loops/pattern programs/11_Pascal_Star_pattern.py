# Pascal Star Pattern

# *
# **
# ***
# ****
# ***
# **
# *


rows = 4

for i in range(rows):
    for j in range(i+1):
        print("*", end="")
    print()

for i in range(1, rows):
    for j in range(rows-i):
        print("*", end="")
    print()


# Explanation

# The Pascal star pattern is formed by combining an increasing triangle and a decreasing triangle.
# In the first loop, the number of stars increases row by row.
# In the second loop, the number of stars decreases row by row.
# I used i+1 to control increasing stars and rows-i to control decreasing stars.
# This creates a symmetric pattern.




# Difference Between Diamond and Pascal Pattern

# In diamond pattern, we manage both spaces and stars to keep the pattern centered.
# In Pascal star pattern, we only control the number of stars without managing spaces.

