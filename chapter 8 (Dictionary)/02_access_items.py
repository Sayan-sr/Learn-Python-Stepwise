# Accessing Items
# We can access the items of a dictionary by referring to its key name, inside square brackets.


# Get the value of the "model" key:
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
print(thisdict["model"])  # Mustang


# There is also a method called get() that will give you the same result:
print(thisdict.get("model"))  # Mustang



# Get Keys
# The keys() method returns a list of all the keys in the dictionary 
print(thisdict.keys())   # dict_keys(['brand', 'model', 'year'])

# The list of the keys is a view of the dictionary, meaning that any changes done to the dictionary will be reflected in the keys list.
# Add a new item to the original dictionary, and see that the keys list gets updated as well:
car = {
"brand": "Ford",
"model": "Mustang",
"year": 1964
}

x = car.keys()  

print(x) #before the change
# dict_keys(['brand', 'model', 'year'])


car["color"] = "white"

print(x) #after the change
# dict_keys(['brand', 'model', 'year', 'color'])



# Get Values
# The vlaues() method will return a new list of all values in the dictionary 
print(thisdict.values())  # dict_values(['Ford', 'Mustang', 1964])


# The list of the values is a view of the dictionary, meaning that any changes done to the dictionary will be reflected in the values list.
mycar = {
"brand": "Ford",
"model": "Mustang",
"year": 1964
}

x = mycar.values()

print(x) #before the change
# dict_values(['Ford', 'Mustang', 1964])
mycar["year"] = 2020

print(x) #after the change
# dict_values(['Ford', 'Mustang', 2020])


# Another example
myNewcar = {
"brand": "Ford",
"model": "Mustang",
"year": 1964
}

x = myNewcar.values()

print(x) #before the change
# dict_values(['Ford', 'Mustang', 1964])

myNewcar["color"] = "red"

print(x) #after the change
# dict_values(['Ford', 'Mustang', 1964, 'red'])



# Get Items
# The items() method will return each item in a dictionary, as tuples in a list.
print(thisdict.items())  # dict_items([('brand', 'Ford'), ('model', 'Mustang'), ('year', 1964)])

# The returned list is a view of the items of the dictionary, meaning that any changes done to the dictionary will be reflected in the items list.

favCar = {
"brand": "Ford",
"model": "Mustang",
"year": 1964
}

x = favCar.items()

print(x) #before the change
# dict_items([('brand', 'Ford'), ('model', 'Mustang'), ('year', 1964)])

favCar["year"] = 2020

print(x) #after the change
# dict_items([('brand', 'Ford'), ('model', 'Mustang'), ('year', 2020)])

# Another example
myfavCar = {
    "brand": "Ford",
"model": "Mustang",
"year": 1964
}

x = myfavCar.items()
print(x)
# dict_items([('brand', 'Ford'), ('model', 'Mustang'), ('year', 1964)])

myfavCar["color"] = "red"
print(x)
# dict_items([('brand', 'Ford'), ('model', 'Mustang'), ('year', 1964), ('color', 'red')])


# Check if Key Exists
# To determine if a specified key is present in a dictionary use the in keyword:

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

if "model" in thisdict:
    print("Yes, 'model' is one of the keys in the thisdict dictionary")










