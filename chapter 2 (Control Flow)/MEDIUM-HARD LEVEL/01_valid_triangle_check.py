# Valid Triangle Check
# Input three sides.
# A triangle is valid if:

# a + b > c
# a + c > b
# b + c > a

a , b, c = map(int, input("enter sides: ").split())

if a + b > c and a + c > b and b + c > a:
    print("valid")

else:
    print("Not valid")