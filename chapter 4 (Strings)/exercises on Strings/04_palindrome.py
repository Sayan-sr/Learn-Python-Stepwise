# Palindrome

# A string is palindrome if it reads same forward and backward.


s = input("enter string: ")

s = s.lower()
s = s.replace(" ", "")

if s == s[::-1]:
    print("Palindrome")

else:
    print("Not Palindrome")