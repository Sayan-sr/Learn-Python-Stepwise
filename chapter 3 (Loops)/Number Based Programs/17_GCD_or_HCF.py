# GCD or HCF 
# The Greatest Common Divisor is the largest number that divides both numbers exactly.

num1 = int(input("enter first number: "))
num2 = int(input("enter second number: "))

GCD = 1

for i in range(1, min(num1, num2) + 1):
    if num1 % i == 0 and num2 % i == 0:
        GCD = i

print(f"GCD: {GCD}")


# Why didn't we write break after finding a common factor?
# We don't stop because there may be a larger common factor later in the loop.
# That's why we keep updating gcd until the loop finishes.