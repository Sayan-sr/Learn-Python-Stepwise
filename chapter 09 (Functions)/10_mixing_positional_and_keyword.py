# mixing positional and keyword arguments 

# Rule: Positional arguments must come first 

def student(name, age, city):
    print(name, age, city)

student("Sayan", city="Kolkata", age=22)  # Output: Sayan 22 Kolkata

# ❌ Wrong:
# student(name="Sayan", 22)

