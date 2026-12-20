# Second Largest Element 

nums = [10, 20, 4, 45, 99]

largest = float('-inf')
second = float('-inf')

for num in nums:
    if num > largest:
        second = largest
        largest = num

    elif num > second and num != largest:   # This line is for avoiding duplicates
        second = num

if second == float('-inf'):
    print("There is no second largest")

else:
    print(f"second largest: {second}")


