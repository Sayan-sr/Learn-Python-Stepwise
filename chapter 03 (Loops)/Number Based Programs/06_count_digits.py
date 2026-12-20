num = int(input("enter a number: "))

if num == 0:
    print(1)

else:
    count = 0

    while num > 0:
        count += 1
        num = num // 10

    print(count)

# if the question is like this: 
# Count exactly what the user typed, including leading zeros.
# then the solution will be: 
number = input("enter a number: ")
print(len(number))