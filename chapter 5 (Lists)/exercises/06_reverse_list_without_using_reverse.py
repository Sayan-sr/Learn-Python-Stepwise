# reverse list without using reverse 

nums = [10, 20, 30]

reversed_list = []

for num in nums:
    reversed_list.insert(0, num)

print(reversed_list)


# another way 
nums = [10, 20, 30, 40, 50]

reversed_nums = nums[::-1]
print(reversed_nums)    
    


# another way 

nums = [10, 20, 30, 40, 50]

left = 0
right = len(nums) - 1

while left < right:
    nums[left], nums[right] = nums[right], nums[left]
    left += 1
    right -= 1

print(nums)