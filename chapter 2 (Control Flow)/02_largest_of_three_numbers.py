# Largest of 3 Numbers

# num1 = int(input("enter first number: "))
# num2 = int(input("enter second number: "))
# num3 = int(input("enter third number: "))

# if num1 > num2 and num1 > num3:
#     print(f"{num1} is largest")

# elif num2 > num1 and num2 > num3:
#     print(f"{num2} is largest")

# else:
#     print(f"{num3} is largest")



# another way 

num1, num2, num3 = map(int, input("enter numbers: ").split())

if num1 > num2 and num1 > num3:
    print(f"{num1} is largest")

elif num2 > num1 and num1 > num3:
    print(f"{num2} is largest")

else:
    print(f"{num3} is largest")


# map() = Take each item, apply this function, and give me the results.