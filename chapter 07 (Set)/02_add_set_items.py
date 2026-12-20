# To add one item to a set use the add() method.

# Add an item
thisset = {"apple", "banana", "cherry"}
thisset.add("mango")
print(thisset)  # {'apple', 'mango', 'banana', 'cherry'}


# To add items from another set into the current set, use the update() method.
myset = {"apple", "banana", "cherry"}
tropical = {"pineapple", "mango", "papaya"}

myset.update(tropical)
print(myset)  # {'cherry', 'apple', 'banana', 'mango', 'pineapple', 'papaya'}



# Add Any Iterable
mynewset = {"apple", "banana", "cherry"}
mylist = ["kiwi", "orange"]

mynewset.update(mylist)
print(mynewset)  # {'cherry', 'banana', 'apple', 'orange', 'kiwi'}





