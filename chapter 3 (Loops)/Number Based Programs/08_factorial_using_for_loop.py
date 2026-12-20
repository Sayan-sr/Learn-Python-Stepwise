num = int(input("enter a number: "))

factorial = 1

for i in range(num, 0, -1):
    factorial *= i

    if i == 1:
        print(i, end="")

    else:
        print(i, end=" x ")


print(" =", factorial)