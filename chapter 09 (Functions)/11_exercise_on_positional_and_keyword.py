# Using Positional Arguments 
def introduce(name, age, city):
    print(name, age, city)

introduce("Sayan", 22, "Kolkata")


# Using Keyword Arguments 
# def introduce(name, age, city):
#     print(name, age, city)

introduce(city="Kolkata", age=22, name="Sayan")


# Mixing Positional and Keyword 
# def introduce(name, age, city):
#     print(name, age, city)

introduce("Sayan", city="Kolkata", age=22)


# Don't need to define the function three times