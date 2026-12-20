# what will be the output ? 

def outer():
    x = 5

    def inner():
        nonlocal x 
        x = x + 3

    inner()
    print(x)

outer()

# The output will be 8 


# Step 1:
# x = 5   # in outer()
# Step 2:

# inner() starts

# nonlocal x

# 👉 This connects x to the outer function’s variable

# Step 3:
# x = x + 3

# 👉 So:

# x = 5 + 3 = 8

# 👉 And this updates outer's x

# Step 4:
# print(x)

# 👉 Prints:

# 8