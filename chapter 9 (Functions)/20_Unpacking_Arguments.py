# Unpacking Arguments

# The * and ** operators can also be used when calling functions to unpack(expand) a list or dictionary into separate arguments. 


# Unpacking Lists with *
# If you have values stored in a list, you can use * to unpack them into individual arguments
def my_function(a, b, c):
    return a + b + c

numbers = [1, 2, 3]
result = my_function(*numbers)  # # Same as: my_function(1, 2, 3)
print(result)


# Unpacking dictionaries with **
# If you have keyword arguments stored in a dictionary, you can use ** to unpack them

# Using ** to unpack a dictionary into keyword arguments
def my_function(fname, lname):
    print("Hello", fname, lname)

person = {
    "fname": "Sayan",
    "lname": "Santra"
}

my_function(**person)  # # Same as: my_function(fname="Emil", lname="Refsnes")