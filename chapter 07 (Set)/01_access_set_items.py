# We cannot access items in a set by referring to an index or a key. 

# But you can loop through the set items using a for loop, or ask if a specified value is present in a set, by using the in keyword.


# Loop through the set, and print the values:

thisset = {"apple", "banana", "cherry"}

for x in thisset:
    print(x)


# Check if "banana" is present in the set
myset = {"apple", "banana", "cherry"}
print("banana" in myset)  # True


# Check if "banana" is NOT present in the set
myNewSet = {"apple", "banana", "cherry"}
print("banana" not in myNewSet)  # False


# Once a set is created, we cannot change its items but we can add new items.