# Perfect Number
# A perfect number is a number that is equal to the sum of its own proper factors except the number itself. 

num = int(input("enter a number: "))

total = 0

if num <= 1:
    print(f"{num} is not a Perfect Number")

else:
    for i in range(1, num):
        if num % i == 0:
            total += i

    if total == num:
        print(f"{num} is a Perfect Number")

    else:
        print(f"{num} is not a Perfect Number")