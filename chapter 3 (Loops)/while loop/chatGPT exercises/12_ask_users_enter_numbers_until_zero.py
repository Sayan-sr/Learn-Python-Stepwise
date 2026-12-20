# # Ask the user to enter numbers repeatedly. Stop when the user enters 0.

while True:

    num = int(input("enter a number: "))

    if num == 0:
        break

    print(num)