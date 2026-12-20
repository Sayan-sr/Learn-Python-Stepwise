nums = [1, 2, 2, 3, 1, 2]

myDict = {}

for num in nums:
    if num in myDict:
        myDict[num] += 1
    else:
        myDict[num] = 1

max_count = 0
answer = None

for key, value in myDict.items():
    if value > max_count:
        max_count = value
        answer = key

print(answer)