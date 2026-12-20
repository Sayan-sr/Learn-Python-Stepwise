# What is **kwargs?
# The **kwargs parameter allows a function to accept any number of keyword arguments.

# Inside the function, kwargs becomes a dictionary containing all the keyword arguments

# example 
def show_details(**details):
    print(details)

show_details(name="Sayan", age=22, city="Kolkata")

# Python internally does:

# details = {
#     "name": "Sayan",
#     "age": 22,
#     "city": "Kolkata"
# }

#  Why the ** ?

# Just like:
# *args  → collects positional arguments into a tuple
# **kwargs → collects keyword arguments into a dictionary


# Example with loop 
def student_info(**data):
    for key, value in data.items():
        print(key, ":", value)

student_info(name="Sayan", age=22, course="Python")

# Here:

# data = {
#     "name": "Sayan",
#     "age": 22,
#     "course": "Python"
# }


# **kwargs with Normal Parameters 
def introduce(name, **details):
    print(f"Name: {name}")

    for key,value in details.items():
        print(key, ":", value)

introduce("Sayan", age=22, city="Kolkata", course="Python")

# Mapping:

# name = "Sayan"

# details = {
#     "age":22,
#     "city":"Kolkata",
#     "course":"Python"
# }


# Important Rule

# **kwargs must be the last parameter in the function.

# Correct:

# def func(a, *args, **kwargs)

# Wrong:

# def func(**kwargs, *args)