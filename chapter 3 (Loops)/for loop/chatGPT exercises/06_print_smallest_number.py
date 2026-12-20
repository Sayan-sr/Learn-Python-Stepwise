# Take 5 numbers from the user.
# Print the smallest number.

smallest_number = None

for x in range(5):
    user_input = int(input(f"enter number {x + 1}: "))

    if smallest_number is None or user_input < smallest_number:
        smallest_number = user_input

print(f"{smallest_number} is the smallest number")