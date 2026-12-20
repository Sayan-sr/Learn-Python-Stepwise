# First non-repeating character


s = input("enter a string: ")

myDict = {}

for ch in s:
    if ch in myDict:
        myDict[ch] += 1

    else:
        myDict[ch] = 1

found = False

for ch in s:
    if myDict[ch] == 1:
        print(ch)
        found = True
        break

if not found:
    print(f"No non repeating character is present in {s}")


# If found → flag becomes True → message will NOT print.

# If never found → flag remains False → message prints.

# I use a flag variable to track whether a valid answer was found while traversing.


# Why loop string again instead of dictionary?
# Because we must return the first non-repeating character 
# in the original order of appearance.
