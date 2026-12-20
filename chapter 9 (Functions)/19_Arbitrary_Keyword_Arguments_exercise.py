# Write a function:

# def print_info(**info):

# Loop through the dictionary and print:

# key -> value

# Call it like this:

# print_info(name="Sayan", age=22, city="Kolkata")

# Expected output:
# name -> Sayan
# age -> 22
# city -> Kolkata

def print_info(**info):
    for key, value in info.items():
        print(key, "->", value)

print_info(name="Sayan", age=22, city="Kolkata")