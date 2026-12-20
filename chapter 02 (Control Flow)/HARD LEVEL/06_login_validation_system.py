# Login Validation System

# Assume:
# Username = "admin"
# Password = "admin123"

# Input username and password from the user.

# Rules:
# If both match → print “Login successful”
# If username correct but password wrong → “Incorrect password”
# If username wrong but password correct → “Incorrect username”
# If both wrong → “Invalid credentials”

correct_username = "admin"
correct_password = "admin123"

username = input("enter username: ")
password = input("enter password: ")

if username == correct_username and password == correct_password:
    print("Login Successful")

elif username == correct_username and password != correct_password:
    print("Incorrect Password")

elif username != correct_username and password == correct_password:
    print("Incorrect Password")

else:
    print("Invalid credentials")

