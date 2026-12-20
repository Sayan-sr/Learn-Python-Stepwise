# Count how many times a letter appears

name = "Sayan"

# count_of_letters = name.count('a')

# print(count_of_letters)

count = 0

for ch in name:
    if ch == "a":
        count += 1

print(count)