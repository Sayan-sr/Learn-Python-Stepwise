# student = {
# "name": "Sayan",
# "age": 22,
# "city": "Kolkata"
# }

# Do these:

#  Remove "city" using pop()
#  Add "course": "Python" using update()
#  Print the final dictionary

student = {
    "name": "Sayan",
    "age": 22,
    "city": "Kolkata"
}

student.pop("city")

student.update({"course": "Python"})

print(student)