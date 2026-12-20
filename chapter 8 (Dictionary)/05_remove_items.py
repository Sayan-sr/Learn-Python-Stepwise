# Removing Items

# The pop() method removes the item with the specified key name:

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

thisdict.pop("model")
print(thisdict)   # {'brand': 'Ford', 'year': 1964}



# The popitem() method removes the last inserted item
myDict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

myDict.popitem()
print(myDict)  # {'brand': 'Ford', 'model': 'Mustang'}



# The del keyword removes the item with the specified key name:
myNewDict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

del myNewDict["model"]
print(myNewDict)  # {'brand': 'Ford', 'year': 1964}


# The del keyword can also delete the dictionary completely
mysecDict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

del mysecDict
# print(mysecDict)


# The clear() method empties the dictionary:
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

thisdict.clear()
print(thisdict)  # {}







