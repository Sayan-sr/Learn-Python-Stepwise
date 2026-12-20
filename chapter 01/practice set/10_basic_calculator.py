# calculator 

num1 = float(input("enter first number: "))
num2 = float(input("enter second number: "))

op = input("choose operation (+, -, *, /): ")

if op == "+":
    print("Result:", num1 + num2)

elif op == "-":
    # if num2 > num1:
    #     print("Subtraction not allowed")
    # else:
        print("Result:", num1 - num2)

elif op == "*":
    print("Result:", num1 * num2)

elif op == "/":
    if num2 != 0:
        print("Result:", num1 / num2)
    else:
        print("Division by zero not allowed")

else:
    print("Invalid operator")



a = 5 
b = 5

print(a == b)
print(a is b)