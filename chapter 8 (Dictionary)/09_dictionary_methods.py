# Dictionary Methods

# clear() Method
# The clear() method removes all the elements from a dictionary
Car = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

Car.clear()
print(Car)  # {}


# copy() Method
# The copy() method returns a copy of the specified dictionary

Car = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

x = Car.copy()
print(x)  # {'brand': 'Ford', 'model': 'Mustang', 'year': 1964}


# get() Method
# The get() method returns the value of a item with the specified key 
Car = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

print(Car.get("model"))  # Mustang


# items() Method
# The items() method returns a view object. The view object contains the key-value pairs of the dictionary, as tuples in a list. The view object will reflect any changes done to the dictionary.
car = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

print(car.items())  # dict_items([('brand', 'Ford'), ('model', 'Mustang'), ('year', 1964)])

car["color"] = "red"
print(car.items())  # dict_items([('brand', 'Ford'), ('model', 'Mustang'), ('year', 1964), ('color', 'red')])


# keys() Method
# The keys() method returns a view object. The view object contains the keys of the dictionary as a list. The view object will reflect any changes done to the dictionary
myNewCar = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

print(myNewCar.keys())  # dict_keys(['brand', 'model', 'year'])

myNewCar["color"] = "red"
print(myNewCar.keys())  # dict_keys(['brand', 'model', 'year', 'color'])


# values() Method
# The values() method returns a view object. The view object contains the values of the dictionary as a list. Tje view object will reflect any changes done to the dictionary.
myFavCar = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

print(myFavCar.values())  # dict_values(['Ford', 'Mustang', 1964])

myFavCar["color"] = "red"
print(myFavCar.values())  # dict_values(['Ford', 'Mustang', 1964, 'red'])



# pop() Method
# The pop() method removes the specified item from the dictionary 
# The value of the removed item is the return value of the pop() method

myLovingCar = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

myLovingCar.pop("model")
print(myLovingCar)  # {'brand': 'Ford', 'year': 1964}


# Another example 
# The value of the removed item is the return value of the pop() method
MyCar = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

x = MyCar.pop("model")
print(x)  # Mustang



# popitem() Method
# The popitem() method removes the item that was last inserted into the dictionary
# The removed item is the return value of the popitem() method, as a tuple.
myGreatCar = {
    "brand": "Toyota",
    "model": "Fortuner",
    "year": 2000
}

myGreatCar.popitem()
print(myGreatCar)  # {'brand': 'Toyota', 'model': 'Fortuner'}


# Another example
# The removed item is the return value of the popitem() method, as a tuple.
MyGreatestCar = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

x = MyGreatestCar.popitem()
print(x)  # ('year', 1964)



# update() Method
# The update() method inserts the specified items to the dictionary.
# The specified items can be a dictionary, or an iterable object with key value pairs.
myFavtCar = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

myFavtCar.update({"color": "white"})
print(myFavtCar)  # {'brand': 'Ford', 'model': 'Mustang', 'year': 1964, 'color': 'white'}