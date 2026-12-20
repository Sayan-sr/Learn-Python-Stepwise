# Take 5 numbers from user.
# Count how many are even and how many are odd.

# Example output:

# Even: 3
# Odd: 2

even_count = 0
odd_count = 0

for x in range(5):
    user_input = int(input(f"enter number {x + 1}: "))

    if user_input % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print(f"Even: {even_count}")
print(f"Odd: {odd_count}")

