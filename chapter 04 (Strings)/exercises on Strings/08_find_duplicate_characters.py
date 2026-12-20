# find duplicate characters

s = input("enter a string: ").lower()

myDict = {}

for ch in s:
    if ch in myDict:
        myDict[ch] += 1

    else:
        myDict[ch] = 1

found = False

for key, value in myDict.items():
    if value > 1:
        print(key)
        found = True
        # break

if not found:
    print(f"There is no duplicate character in {s}")


