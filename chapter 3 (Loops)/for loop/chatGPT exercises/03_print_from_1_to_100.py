# Print numbers from 1 to 100.

# But:

# if divisible by 3 → print "Fizz"
# if divisible by 5 → print "Buzz"
# if both → print "FizzBuzz"
# else → print number

for x in range(1, 101):
    if x % 3 == 0 and x % 5 == 0:
        print("FizzBuzz")
    elif x % 3 == 0:
        print("Fizz")
    elif x % 5 == 0:
        print("Buzz")
    else:
        print(x)


# Quick memory trick
# BOTH → ONE → ONE → ELSE


# Golden Rule in condition chains

# Put the most specific / strict condition first.
# “divisible by both” is stricter than “only 3” or “only 5”.