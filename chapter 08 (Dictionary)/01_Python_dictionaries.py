# create a dictionary and print it.
thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}
print(thisdict)


# Dictionary items are presented in key:value pairs and can be referred to by using the key name 
thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}
print(thisdict["brand"])  # Ford



# Duplicates Not Allowed
# Dictionaries cannot have two items with the same key. 

# Duplicate values will overwrite the existing values 
thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964,
    "year": 2020
}
print(thisdict)



# Dictionary Length
# To determine how many items a dictionary has, use the len() function 
print(len(thisdict))  # 3




# Dictionary Items - Data Types
# The values in dictionary items can be of any data type:

# Example
# String, int, boolean, and list data types:

thisdict = {
  "brand": "Ford",
  "electric": False,
  "year": 1964,
  "colors": ["red", "white", "blue"]
}



# type()
# From Python's perspective, dictionaries are defined as objects with the data type 'dict': <class 'dict'>
print(type(thisdict))  # <class 'dict'>
