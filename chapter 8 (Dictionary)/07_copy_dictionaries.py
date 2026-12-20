# There are ways to make a copy, one way is to use the built-in Dictionary method copy().


# Make a copy of a dictionary with the copy() method
thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

myDict = thisdict.copy()
print(myDict)  # {'brand': 'Ford', 'model': 'Mustang', 'year': 1964}


# Another way to make a copy is to use the built-in function dict().

# Make a copy of a dictionary with the dict() function:
thisDict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

mydict = dict(thisDict)
print(mydict)  # {'brand': 'Ford', 'model': 'Mustang', 'year': 1964}



