# Increasing sequence
# 1
# 12
# 123
# 1234

rows = 4

for i in range(1, rows+1):
    for j in range(1, i+1):
        print(j, end="")
    print()





# Dry Run 
# i = 1

# inner → range(1, 2) → prints 1

# i = 2

# inner → range(1, 3) → prints 1 2

# i = 3

# inner → range(1, 4) → prints 1 2 3

# i = 4

# inner → range(1, 5) → prints 1 2 3 4