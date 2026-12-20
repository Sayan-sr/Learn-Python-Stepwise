# Search for a number in a list. If found, print "Found" and stop searching using break.

numbers = [10, 45, 75, 68, 49, 37]

target = int(input("enter a number: "))

found = False

for num in numbers:
    if num == target:
        found = True
        print("Found!")
        break


if not found:
    print("Not Found!")


# Another way 
numbers = [10, 45, 75, 68, 49, 37]

target = int(input("Enter number: "))

for num in numbers:
    if num == target:
        print("Found")
        break
    
else:
    print("Not Found")