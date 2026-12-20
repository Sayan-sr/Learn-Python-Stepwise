# Take numbers until user enters 0
# Then print the sum.

# total = 0

# i = 1

# while i > 0:
#     user_input = int(input(f"enter number {i}: "))

#     if user_input != 0:
#         total += user_input
#     else:
#         break
#     i += 1

# print(total)


# This is cleaner professional way

total = 0

while True:
    user_input = int(input("enter number: "))

    if user_input == 0:
        break

    total += user_input

print(f"Sum: {total}")