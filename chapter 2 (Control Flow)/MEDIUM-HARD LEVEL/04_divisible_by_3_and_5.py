# Divisible by 3 and 5
# Input a number:

# divisible by both → print “Divisible by 3 and 5”

# only by 3 → print “Divisible by 3”
# only by 5 → print “Divisible by 5”
# else → “Not divisible”

num = int(input("enter a number: "))

if num % 3 == 0 and num % 5 == 0:
    print(f"{num} is Divisible by 3 and 5")

elif num % 3 == 0:
    print(f"{num} is divisible by 3")

elif num % 5 == 0:
    print(f"{num} is divisible by 5")

else:
    print("Not divisible")


#     Golden rule:

# Divisibility → always use %

# Comparison → use ==, <, >