# 3 important lambda uses 

# Lambda with map()

# used to apply a function to every element of a list 

# The syntax of map() is 
# map(function, iterable)

# | Part       | Meaning                          |
# | ---------- | -------------------------------- |
# | `function` | what operation should be applied |
# | `iterable` | the list/tuple to process        |

# So here:
# map(lambda x: x * x, nums)

# means:
# apply → lambda x: x*x
# to → nums

# Python internally does something like:

# x = 1 → 1*1 → 1
# x = 2 → 2*2 → 4
# x = 3 → 3*3 → 9
# x = 4 → 4*4 → 16

# Result:

# [1, 4, 9, 16]

# But map() returns a map object, so we convert it to a list:

# list(...)

# Final:  [1, 4, 9, 16]



nums = [1, 2, 3, 4]
squares = list(map(lambda x: x * x, nums))
print(squares)  # Output: [1, 4, 9, 16]

# Explanation:
# 1 -> 1*1
# 2 -> 2*2
# 3 -> 3*3
# 4 -> 4*4



# Lambda with filter()
# Used to filter elements based on a condition 


# The syntax of filter() is 
# filter(function, iterable)

nums = [1, 2, 3, 4, 5, 6]
evens = list(filter(lambda x: x % 2 == 0, nums))
print(evens)  # Output: [2, 4, 6]

# Explanation:
# 1 -> remove 
# 2 -> keep 
# 3 -> remove
# 4 -> keep 
# 5 -> remove
# 6 -> keep 



# Lambda with sorted()
students = [("Sayan", 22), ("Disha", 21), ("Rahul", 23)]
sorted_students = sorted(students, key=lambda x: x[1])
print(sorted_students)  # Output: [('Disha', 21), ('Sayan', 22), ('Rahul', 23)]

# Explanation: 
# x[1] -> age 
# sorting happens by age 



# Step 1: Understand the Data
# students = [("Sayan", 22), ("Disha", 21), ("Rahul", 23)]

# This is a list of tuples.

# Each tuple is like:

# (name, age)

# So:

# ("Sayan", 22)
# ("Disha", 21)
# ("Rahul", 23)


# Step 2: What does sorted() do normally?

# If you just write:

# sorted(students)

# Python will sort by the first element (name):

# [('Disha', 21), ('Rahul', 23), ('Sayan', 22)]

# Because it compares alphabetically.

# Step 3: But we want to sort by AGE

# So we use:

# sorted(students, key=lambda x: x[1])
# Step 4: What does lambda x: x[1] mean?

# This is the MOST IMPORTANT part.

#  x = each element of the list

# So during sorting:

# x = ("Sayan", 22)
# x = ("Disha", 21)
# x = ("Rahul", 23)

# Now:

# x[1]

# means → second value (age)

# Step 5: What Python actually does internally

# Python transforms your list like this:

# Original	Key Value (x[1])
# ("Sayan", 22)	22
# ("Disha", 21)	21
# ("Rahul", 23)	23


# Step 6: Now Python sorts based on these values

# Sort by:

# 21 → 22 → 23

# So order becomes:

# ("Disha", 21)
# ("Sayan", 22)
# ("Rahul", 23)

# Step 7: Final Output
# [('Disha', 21), ('Sayan', 22), ('Rahul', 23)]
# Super Simple Way to Remember

# Think like this:

# key = lambda x: x[1]

# “Hey Python, ignore everything else and just look at index 1 (age) while sorting.”

# Step 8: Even Simpler Analogy

# Imagine this list:

# [("A", 5), ("B", 2), ("C", 9)]

# If you say:

# key=lambda x: x[1]

# Python sees:

# 5, 2, 9

# Sorts:

# 2, 5, 9

# Final:

# [("B", 2), ("A", 5), ("C", 9)]

# Step 9: Without Lambda (for clarity)

# Same thing written normally:

# def get_age(x):
#     return x[1]

# sorted(students, key=get_age)

# Lambda is just a shortcut.

# Final One-Line Understanding

# key=lambda x: x[1]
# means
# “Sort using the second value of each item.”


# can we just write lambda x: x[1] ??????????????
# Short answer:

# No, you cannot just write lambda x: x[1] alone
# You must write it with key=

# Now let’s understand why clearly.

# 1️⃣ What sorted() expects

# The syntax of sorted() is:

# sorted(iterable, key=None)

# So it expects:

# First → the list

# Second → a function that tells how to sort

# 2️⃣ Why we write key=lambda ...
# sorted(students, key=lambda x: x[1])

# Here:

# key= → tells Python: “use this function for sorting”

# lambda x: x[1] → is that function

# 3️⃣ What happens if you DON’T write key=

# If you try:

# sorted(students, lambda x: x[1])

# ❌ This gives an error

# Because Python thinks:

# sorted(iterable, ???)

# But the second argument must be named key, not just a random function.

# 4️⃣ Simple Analogy

# Think of sorted() like this:

# sorted(data, key=rule)

#  “Sort this data using this rule”

# So:

# key=lambda x: x[1]

# means:

#  “Use this rule: take the second value”