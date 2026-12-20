# keyword arguments
# In Python, keyword arguments are a way of passing values into a function by explicitly stating the parameter's name, using the key=value syntax. 

# Order does not matter here 

def info(name, city):
    print(name, city)

info(city="Kolkata", name="Sayan")  # Output: Sayan Kolkata



# Example with three parameters 
def students(name, age, city):
    print(name, age, city)

students(city="Kolkata", name="Sayan", age=22)  # Output: Sayan 22 Kolkata