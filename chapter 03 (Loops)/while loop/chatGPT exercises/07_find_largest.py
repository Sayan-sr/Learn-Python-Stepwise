# Take numbers from user 5 times.
# Find the largest.

largest_number = None

i = 0

while i < 5:
    user_input = int(input(f"enter number {i + 1}: "))

    if largest_number is None or user_input > largest_number:
        largest_number = user_input
    i += 1

print(f"largest number is: {largest_number}")