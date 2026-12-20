name = input("enter your name: ")

# print(name[::-1])

rev = ""

for ch in name:
    rev = ch + rev

print(rev)