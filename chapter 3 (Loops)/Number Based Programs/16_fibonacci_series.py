# Fibonacci Series 
# A Fibonacci series is a sequence in which every number is the sum of the previous two numbers.

num = int(input("enter a number: "))

first = 0
second = 1

if num <= 0:
    print("Invalid Input")

elif num == 1:
    print(first)

else:
    print(first)
    print(second)

    for i in range(num - 2):
        next_num = first + second
        print(next_num)

        first = second
        second = next_num
    


