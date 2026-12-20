# Character Type Checker
# Input a single character:

# lowercase letter
# uppercase letter
# digit
# special character

ch = input("enter character: ")

if len(ch) != 1:
    print("Please enter only one character")

elif "a" <= ch <= "z":
    print("This is a lowercase letter")

elif "A" <= ch <= "Z":
    print("This is an Uppercase letter")

elif "0" <= ch <= "9":
    print("This is a digit")

else:
    print("This is a special character")