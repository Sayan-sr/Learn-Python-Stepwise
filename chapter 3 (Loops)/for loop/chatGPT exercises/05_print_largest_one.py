# Take 5 numbers from user.
# Print the largest one.

largest_number = None

for x in range(5):

    user_input = int(input(f"enter number {x + 1}: "))

    if largest_number is None or user_input > largest_number:
        largest_number = user_input


print(f"{largest_number} is the largest number")




# another way 
# largest_number = int(input("enter number: "))

# for x in range(5):
#     user_input = int(input(f"enter number {x + 1}: "))

#     if user_input > largest_number:
#         largest_number = user_input

# print(f"{largest_number} is the largest number")