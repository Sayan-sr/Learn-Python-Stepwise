# Strong Number
# A Strong Number is a number whose sum of the factorial of its digits is equal to the original number. 

num = int(input("enter a number: "))

original = num
total = 0

if num <= 0:
    print("Not Strong Number")

else:
    while num > 0:
        digit = num % 10

        factorial = 1

        for i in range(1, digit + 1):
            factorial *= i

        total += factorial

        num = num // 10

    if original == total:
        print("Strong Number")

    else:
        print("Not Strong Number")