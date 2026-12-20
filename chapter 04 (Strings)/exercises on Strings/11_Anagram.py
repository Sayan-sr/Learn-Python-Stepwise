# What is Anagram ?
# Two strings are called anagrams if they contain same characters with the same frequency, but the order of the characters can be different.

# We can verify an anagram by comparing character frequencies or by sorting both strings and checking equality.


s1 = input("enter a string: ").lower()
s2 = input("enter another string: ").lower()

myDict1 = {}
myDict2 = {}


if len(s1) != len(s2):
    print("Not Anagram!")

else:
    for ch in s1:
        if ch in myDict1:
            myDict1[ch] += 1

        else:
            myDict1[ch] = 1

    for ch in s2:
        if ch in myDict2:
            myDict2[ch] += 1
        
        else:
            myDict2[ch] = 1

    if myDict1 == myDict2:
        print("Anagram")
    else:
        print("Not Anagram")




# Another way to solve this 
string1 = input("enter a string: ").lower()
sorted_string_1 = sorted(string1)

string2 = input("enter another string: ").lower()
sorted_string_2 = sorted(string2)

if sorted_string_1 == sorted_string_2:
    print("Anagram")
else:
    print("Not Anagram")

# print(sorted_string_1)
# print(sorted_string_2)



