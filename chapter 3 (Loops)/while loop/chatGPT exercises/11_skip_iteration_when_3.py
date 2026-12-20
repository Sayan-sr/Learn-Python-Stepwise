# skip iteration when i is 3 

i = 0

while i <= 5:
    i += 1
    if i == 3:
        continue
    print(i)


# In while loop we increased i before continue.
# Otherwise infinite loop