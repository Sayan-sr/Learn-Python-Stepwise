# Ask password until correct password is entered.

password = "Admin123"

while True:
    enter_password = input(f"enter password: ")

    if password == enter_password:
        print("Login Successful")
        break
    print("Wrong Password. Try Again")
        