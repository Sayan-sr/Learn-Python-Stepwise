# students = {
#     1: {"name": "Sayan", "age": 22},
#     2: {"name": "Disha", "age": 21},
#     3: {"name": "Rahul", "age": 23}
# }

# Print only the names like this:

# Sayan
# Disha
# Rahul

students = {
    1: {
        "name": "Sayan",
        "age": 22
    },
    2: {
        "name": "Disha",
        "age": 21
    },
    3: {
        "name": "Rahul",
        "age": 23
    }
}

for x in students.values():
    print(x["name"])



# students.values()

# This returns all inner dictionaries:

# {"name": "Sayan", "age": 22}
# {"name": "Disha", "age": 21}
# {"name": "Rahul", "age": 23}

# Access the name

# x["name"]

# So output becomes:

# Sayan
# Disha
# Rahul

# Alternative way
for key, value in students.items():
    print(value["name"])

