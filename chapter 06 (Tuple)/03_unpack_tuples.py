# Unpacking a tuple

fruits = ("apple", "banana", "cherry")

(green, yellow, red) = fruits

print(green)
print(yellow)
print(red)

# The number of variables must match the number of values in the tuple, if not, you must use an asterisk to collect the remaining values as a list.

myfruits = ("apple", "banana", "cherry", "strawberry", "raspberry")

(pink, orange, *rosybrown) = myfruits

print(pink)
print(orange)
print(rosybrown)
# Output
# apple
# banana
# ['cherry', 'strawberry', 'raspberry']


# If the asterisk is added to another variable name than the last, Python will assign values to the variable until the number of values left matches the number of variables left.

my_New_Fruits = ("apple", "mango", "papaya", "pineapple", "cherry")

(black, *skyblue, blue) = my_New_Fruits

print(black)
print(skyblue)
print(blue)
# Output
# apple
# ['mango', 'papaya', 'pineapple']
# cherry