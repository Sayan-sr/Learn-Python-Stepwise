# Take 5 numbers.
# Find their average.

total = 0

for x in range(5):
    user_input = int(input(f"enter number {x + 1}: "))
    total += user_input


average = total / 5

print(average)