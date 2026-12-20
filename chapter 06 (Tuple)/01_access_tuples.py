# we can access tuple items by referring to the index number, inside square brackets:

fruits = ("apple", "banana", "cherry")

print(fruits[1])
print(fruits[-1])  # Negative indexing


# Range of Indexes
# You can specify a range of indexes by specifying where to start and where to end the range.
# When specifying a range, the return value will be a new tuple with the specified items.

# Return the third, fourth, and fifth item:
thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
print(thistuple[2:5])

print(thistuple[:4])  # By leaving out the start value, the range will start at the first item

print(thistuple[2:])  # By leaving out the end value, the range will go on to the end of the tuple

# Range of Negative Indexes
print(thistuple[-4:-1])  # This example returns the items from index -4 (included) to index -1 (excluded)


# Check if Item Exists
# To determine if a specified item is present in a tuple use the in keyword
if "apple" in thistuple:
    print("Yes, 'apple' is in the fruits tuple")

