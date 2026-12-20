# count vowels and consonants 

s = input("enter word: ")

s = s.lower()

vowels = "aeiou"

vowel_count = 0
consonant_count = 0

for ch in s:
    if ch.isalpha():
        if ch in vowels:
            vowel_count += 1
        else:
            consonant_count += 1

print(f"vowels: {vowel_count}")
print(f"consonants: {consonant_count}")