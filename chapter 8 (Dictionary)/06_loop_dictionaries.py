# When looping through a dictionary, the return value are the keys of the dictionary, but there are methods to return the values as well.


thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

for x in thisdict:
    print(x)  # return values are the keys of the dictionary


# Print all values in the dictionary, one by one
for x in thisdict:
    print(thisdict[x])  



# We can also use the values() method to return values of a dictionary 
for x in thisdict.values():
    print(x)



# We can also use the values() method to return values of a dictionary 
for x in thisdict.keys():
    print(x)


# Loop through both keys and values, by using the items() method:
for x, y in thisdict.items():
    print(x, y)

