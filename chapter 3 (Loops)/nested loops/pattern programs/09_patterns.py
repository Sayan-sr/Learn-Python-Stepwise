#    *
#   ***
#  *****    
# *******


# for i in range(4):
#     for j in range(4-i-i+2):
#         print(" ", end="")
#     for k in range(i+i+1):
#         print("*", end=" ")
#     print()


rows = 4

for i in range(rows):
    for j in range(rows-i-1):
        print(" ", end="")
    for k in range(2*i+1):
        print("*", end="")
    print()