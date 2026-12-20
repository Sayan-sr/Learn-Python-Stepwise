# Number Range Check
# Input a number.
# Check whether it lies between 10 and 50 (inclusive).

n = int(input("enter a number: "))

if 10 <= n <= 50:
    print(f"{n} is in the range")

else:
    print(f"{n} is not in range")