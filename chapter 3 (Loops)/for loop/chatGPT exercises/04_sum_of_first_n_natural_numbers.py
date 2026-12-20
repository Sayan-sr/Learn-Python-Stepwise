# Take a number n.
# Find the sum of numbers from 1 to n.

# Example:
# n = 5 → 1+2+3+4+5 = 15


n = int(input("enter a number: "))

total = 0

for x in range(1, n+1):
    total += x

print(total)