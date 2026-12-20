names = ["Sayan", "Disha", "Rahul"]

lowercase = [name.lower() for name in names]

print(lowercase)


# without comprehension 
lowercase = []

for name in names:
    lowercase.append(name.lower())

print(lowercase)