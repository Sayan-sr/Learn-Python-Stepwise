# 1 2 3
# 6 5 4
# 7 8 9

num = 1

for i in range(3):    # rows 
    row = []

    for j in range(3):     # collects numbers first
        row.append(num)
        num += 1

    if i % 2 == 1:     # If row is odd → reverse
        row.reverse()

    for val in row:     # print the row
        print(val, end=" ")

    print()


# first store numbers in a list
# then reverse if needed
# then print



# Step-by-step Dry Run
# 👉 Before loop starts
# num = 1

# 👉 Row 0 (i = 0)
# row = []

# inner loop runs 3 times

# j = 0
# append 1 → row = [1]
# num = 2

# j = 1
# append 2 → row = [1, 2]
# num = 3

# j = 2
# append 3 → row = [1, 2, 3]
# num = 4

# Should we reverse?
# i % 2 == 1 ?
# 0 % 2 = 0 ❌ NO


# So keep as it is.

# Print row
# 1 2 3

# 👉 Row 1 (i = 1)
# row = []

# inner loop

# j = 0
# append 4 → row = [4]
# num = 5

# j = 1
# append 5 → row = [4, 5]
# num = 6

# j = 2
# append 6 → row = [4, 5, 6]
# num = 7

# Reverse or not?
# i % 2 == 1 ?
# 1 % 2 = 1 ✅ YES


# So:

# row = [6, 5, 4]

# Print
# 6 5 4

# 👉 Row 2 (i = 2)
# row = []

# inner loop

# append 7 → [7] → num = 8
# append 8 → [7,8] → num = 9
# append 9 → [7,8,9] → num = 10

# Reverse?
# 2 % 2 = 0 ❌ NO

# Print
# 7 8 9

# 🎯 Final Output
# 1 2 3
# 6 5 4
# 7 8 9