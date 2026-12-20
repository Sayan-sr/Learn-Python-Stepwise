# Armstrong Number 
# An Armstrong number is a number in which the sum of its digits raised to the power of the total number of digits is equal to the original number.

num = int(input("Enter number: "))

original = num
power = len(str(num))
total = 0

while num > 0:
    digit = num % 10
    total = total + digit ** power
    num = num // 10

if total == original:
    print("Armstrong")
else:
    print("Not Armstrong")


# Explanation 
# "I take a number as input and store it in original because I will modify it later.

# Then I count the number of digits using len(str(num)).
# This gives me the power value.

# Now I run a loop to extract each digit from the end.
# For every digit, I raise it to the calculated power and keep adding it to a variable called total.

# After the loop ends, I compare this sum with the original number.
# If they are equal, it is an Armstrong number."



# Another way to solve it 
number = int(input("enter a number: "))

original_number = number
sum_total = 0
count = 0

while number > 0:
    count += 1
    number = number // 10

number = original_number

while number > 0:
    digit = number % 10
    sum_total = sum_total + digit ** count
    number = number // 10


if sum_total == original_number:
    print("Armstrong number")

else:
    print("Not Armstrong Number")