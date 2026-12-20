# If exponent is not given → square the number
# If exponent is given → use that value


def power(base, exponent = 2):
    return base ** exponent

result1 = power(5)
print(f"Square of 5 is {result1}")

result2 = power(2, 3)
print(f"2 to the power 3 is {result2}")