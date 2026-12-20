# Else in For Loop

# The else keyword in for loop specifies a block of code to be executed when the loop is finished.



# Print all numbers from 0 to 5, and print a message when the loop has ended:

for x in range(6):
    print(x)

else:
    print("Finally finished!")



print("-" * 50)



# The else block will not be executed if the loop is stopped by a break statement.

# Break the loop when x is 3
for x in range(6):
    if x == 3:
        break
    print(x)

else:
    print("Finally finished!")  #If the loop breaks, the else block is not executed.
