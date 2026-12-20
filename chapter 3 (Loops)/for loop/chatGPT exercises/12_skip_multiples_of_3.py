# Print numbers from 1 to 10
# but do not print multiples of 3.

# for x in range(1, 11):
#     if x % 3 == 0:
#         continue
#     print(x)
    


i = 0

while i < 10:
    i += 1
    if i % 3 == 0:
        continue
    print(i)