# Palindrome Number 
# A Palindrome number is a number that remains the same when its digits are reversed. 
# In simple words, reading it from left to right or right to left gives the same value. 


num = int(input("enter a number: "))

original = num
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

if original == reverse:
    print("Palindrome")

else:
    print("Not Palindrome")