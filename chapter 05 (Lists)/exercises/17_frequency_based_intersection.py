# Frequency-based intersection

list1 = [2, 2, 2, 2]
list2 = [2, 2]

result = []

for num in list1:
    if num in list2:
        result.append(num)
        list2.remove(num)

print(result)