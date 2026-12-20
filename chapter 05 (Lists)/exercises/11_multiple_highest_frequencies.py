# multiple highest frequencies

nums = [1, 2, 2, 1, 3]

freq = {}

for num in nums:
    if num in freq:
        freq[num] += 1

    else:
        freq[num] = 1

max_freq = max(freq.values())

for key, value in freq.items():
    if value == max_freq:
        print(key)