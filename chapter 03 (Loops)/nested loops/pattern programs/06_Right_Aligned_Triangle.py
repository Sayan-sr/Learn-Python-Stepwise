#     *
#    * *
#   * * *
#  * * * *
# * * * * *


for i in range(5):
    for j in range(2*(5 - i - 1)):
        print(end=" ")
    for k in range(i + 1):
        print("*", end=" ")    
    print()


# for this code the output is the below output

for i in range(5):
    for j in range(5-i-1):
        print(" ", end="")
    for k in range(i+1):
        print("*", end=" ")
    print()


# output 
#     *
#    * *
#   * * *
#  * * * *
# * * * * *

# Short Memory Trick
# Row starts →
#     push right with spaces
#     print stars
# Row ends →
#     go next line




# If shape is same, position changes  →
# then pattern is same and formatting is different  

# If you change spaces → position shifts 
# If you change stars → shape changes 