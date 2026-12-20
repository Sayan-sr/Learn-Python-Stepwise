nums = [1, 2, 2, 3, 1]

myDict = {}

for num in nums:
    if num in myDict:
        myDict[num] += 1

    else:
        myDict[num] = 1

print(myDict)