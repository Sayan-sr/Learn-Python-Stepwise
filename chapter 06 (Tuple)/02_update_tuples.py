# Change Tuple Values

# Once a tuple is created, you cannot change its values. Tuples are unchangeable, or immutable as it also is called.
# But there is a workaround. You can convert the tuple into a list, change the list, and convert the list back into a tuple.


# Convert the tuple into a list to be able to change it:
x = ("apple", "banana", "cherry")
y = list(x)
y[1] = "kiwi"
x = tuple(y)
print(x)


# Add Items
thistuple = ("apple", "banana", "cherry")
y = list(thistuple)
y.append("mango")
thistuple = tuple(y)
print(thistuple)

# Add tuple to a tuple
# if we want to add one item, (or many), create a new tuple with the item(s), and add it to the existing tuple
mytuple = ("apple", "banana", "cherry")
y = ("orange",)
mytuple += y
print(mytuple)



# Remove Items
# Tuples are unchangeable, so you cannot remove items from it, but we can use the same workaround as we used for changing and adding tuple items
my_New_Tuple = ("apple", "banana", "cherry")
y = list(my_New_Tuple)
y.remove("banana")
my_New_Tuple = tuple(y)
print(my_New_Tuple)


# Delete Tuple 
this_new_tuple = ("apple", "banana", "cherry")
del this_new_tuple
print(this_new_tuple)  #this will raise an error because the tuple no longer exists
                       # NameError: name 'this_new_tuple' is not defined