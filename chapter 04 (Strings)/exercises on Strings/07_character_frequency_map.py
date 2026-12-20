# Character frequency

s = input("enter string: ")

myDict = {}

for ch in s:
    if ch in myDict:
        myDict[ch] += 1

    else:
        myDict[ch] = 1

print(myDict)

#Think of it like this
# character -> key 
# count -> value 

# "If the character already exists in dictionary, I increment its count; otherwise I initialize it with 1."

