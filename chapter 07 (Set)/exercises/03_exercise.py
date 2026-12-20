list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]

mySet1 = set(list1)
mySet2 = set(list2)

mySet3 = list(mySet1 & mySet2)
print(mySet3)