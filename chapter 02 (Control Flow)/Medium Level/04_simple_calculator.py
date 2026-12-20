# Simple Calculator
# Input two numbers and an operator (+ - * /)
# Perform the operation using if-elif.


num1 = int(input("enter number: "))
num2 = int(input("enter number: "))

op = input("choose operation: (+, -, *, /): ")

if op == "+":
    print(num1 + num2)

elif op == "-":
    print(num1 - num2)

elif op == "*":
    print(num1 * num2)

elif op == "/":
    if num2 != 0:
        print(num1 / num2)
    else:
        print("Division by zero is not allowed!")

else:
    print("Invalid operator")