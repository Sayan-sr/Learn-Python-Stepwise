# Reverse decreasing numbers

# 4321
# 321
# 21
# 1

rows = 4

for i in range(rows):
    for j in range(rows-i, 0, -1):
        print(j, end="")
    print()




# Step-by-step execution
# i = 0

# start = 4 → prints
# 4 3 2 1

# i = 1

# start = 3 → prints
# 3 2 1

# i = 2

# start = 2 → prints
# 2 1

# i = 3

# start = 1 → prints
# 1