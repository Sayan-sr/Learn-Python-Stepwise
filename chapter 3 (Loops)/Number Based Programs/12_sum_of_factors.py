# Find the sum of all factors.

num = int(input("enter a number: "))

total = 0

for i in range(1, num+1):
    if num % i == 0:
        total += i

print(total)