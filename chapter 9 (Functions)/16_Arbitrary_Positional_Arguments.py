# What is *args?
# The *args parameter allows a function to accept any number of positional arguments.

# Inside the function, args becomes a tuple containing all the passed arguments

# sum of numbers using arbitrary arguments 

def sum_numbers(*numbers):  # *numbers means collect all arguments into a tuple

    total = 0

    for num in numbers:
        total += num

    return total

result1 = sum_numbers(1, 2, 3)
print(f"The result is: {result1}")

result2 = sum_numbers(10, 20, 30, 40)
print(f"The result is: {result2}")


# So when we call:

# sum_numbers(1,2,3)

# Python internally does:

# numbers = (1,2,3)




# Important Rule: *args collects positional arguments only.

# Example:

def func(*args):
    print(args)

func(1, 2, 3)


# Output: (1, 2, 3)

# But if you try:
# func(a=1, b=2)

# It will give error, because those are keyword arguments.
# Keyword arguments are handled by **kwargs


# *args with normal parameters 
def student(name, *marks):
    print(name, marks)

student("Sayan", 90, 85, 80)