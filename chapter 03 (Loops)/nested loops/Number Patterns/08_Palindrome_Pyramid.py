# Palindrome pyramid
# 1
# 121
# 12321


rows = 3

for i in range(1, rows+1):
    for j in range(1, i+1):
        print(j, end="")
    for k in range(i-1, 0, -1):
        print(k, end="")
    print()


# Step 1 → Outer Loop (Rows)
# for i in range(1, rows+1):


# This decides which row we are printing.

# Since rows = 3,
# i will be:

# i = 1
# i = 2
# i = 3


# So loop runs 3 times → 3 rows.

# Step 2 → Increasing Part
# for j in range(1, i+1):
#     print(j, end="")


# This prints from 1 to row number.

# Row 1 → i = 1
# range(1, 2) → 1


# prints:

# 1

# Row 2 → i = 2
# range(1, 3) → 1 2


# prints:

# 12

# Row 3 → i = 3
# range(1, 4) → 1 2 3


# prints:

# 123


# So after this loop, we have:

# 1
# 12
# 123


# But we still need the mirror.

# Step 3 → Decreasing Part
# for k in range(i-1, 0, -1):
#     print(k, end="")


# This prints backwards, but we skip the last number to avoid repeating.

# Why start from i-1?

# Because i is already printed in increasing.

# Example row 3:

# We printed 123

# If we again start from 3,
# it becomes 123321 ❌

# We want:

# 12321


# So start from 2.

# Row 1 → i = 1
# range(0, 0, -1)


# Nothing prints.

# Output:

# 1

# Row 2 → i = 2
# range(1, 0, -1) → 1


# After 12, it prints:

# 1


# Row becomes:

# 121

# Row 3 → i = 3
# range(2, 0, -1) → 2 1


# After 123, it prints:

# 21


# Row becomes:

# 12321

# Step 4 → Move to New Line
# print()


# Very important.

# Without this, everything prints in one line.