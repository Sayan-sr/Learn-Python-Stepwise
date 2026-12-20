# Sum from 1 to n

n = int(input("enter a number: "))

total = 0
i = 1

while i <= n:
    total += i
    i += 1

print(f"sum: {total}")