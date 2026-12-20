# Rotate List by 1 (Right Rotation)

nums = [10, 20, 30, 40]

last_element = nums[-1]

nums.insert(0, last_element)

nums.pop()

print(nums)


# another way 
nums.insert(0, nums.pop())

print(nums)