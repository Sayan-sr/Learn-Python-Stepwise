# Loop Through a Tuple

thistuple = ("apple", "banana", "cherry")
for x in thistuple:
    print(x)

# Output
# apple
# banana
# cherry



# Loop Through the Index Numbers
# Use the range() and len() functions to create a suitable iterable.
my_tuple = ("apple", "banana", "cherry")
for i in range(len(my_tuple)):
    print(my_tuple[i])

# Output
# apple
# banana
# cherry


# Using a While Loop
my_new_tuple = ("apple", "banana", "cherry")

i = 0
while i < len(my_new_tuple):
    print(my_new_tuple[i])
    i += 1

# Output
# apple
# banana
# cherry