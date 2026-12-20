# data = ("Sayan", "Disha", "Rahul", "Sayan", "Amit")

# Print:

#  How many times "Sayan" appears
#  Index of "Disha"
#  Length of tuple


data = ("Sayan", "Disha", "Rahul", "Sayan", "Amit")

print(data.count("Sayan"))
print(data.index("Disha"))
print(len(data))


print(f"Sayan appears {data.count('Sayan')} times")
print(f"Index of Disha is {data.index('Disha')}")
print(f"There are {len(data)} items in the tuple")
