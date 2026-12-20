# Largest of Two Numbers
# Input two numbers and print the larger one.

num1, num2 = map(int, input("enter numbers: ").split())

if num1 > num2:
    print(num1)
elif num2 > num1:
    print(num2)
else:
    print("Both are equal")