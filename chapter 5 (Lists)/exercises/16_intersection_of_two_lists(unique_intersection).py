# Intersection of Two Lists (Unique Intersection)

list1 = [1, 2, 2, 3, 4]
list2 = [2, 3, 4, 5, 6, 2]


result = []
printed = []

for num in list1:
    if num in list2:
        if num not in printed:
            printed.append(num)


print(printed)
