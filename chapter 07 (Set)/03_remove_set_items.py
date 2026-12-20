# To remove an item in a set, use the remove(), or the discard() method.


# using the remove() method
thisset = {"apple", "banana", "cherry"}
thisset.remove("banana")
print(thisset)   # {'cherry', 'apple'}
#  If the item to remove does not exist, remove() will raise an error.


# using the discard() method
thisnewset = {"apple", "banana", "cherry"}
thisnewset.discard("banana")
print(thisnewset)   # {'apple', 'cherry'}
# If the item to remove does not exist, discard() will NOT raise an error.


# You can also use the pop() method to remove an item, but this method will remove a random item, so you cannot be sure what item that gets removed.
# The return value of the pop() method is the removed item.

myset = {"apple", "banana", "cherry", "mango"}
x = myset.pop()
print(x)
print(myset)


# The clear() method empties the set
mynewset = {"apple", "banana", "cherry"}
mynewset.clear()
print(mynewset)   # set()


# The del keyword will delete the set completely
thisisnewset = {"apple", "banana", "cherry", "mango", "papaya"}
del thisisnewset
print(thisisnewset)

