# Reverse each word, but keep word order same.

sentence = input("enter a sentence: ")

words = sentence.split()

reversed_words = []

for word in words:
    reversed_words.append(word[::-1])

print(" ".join(reversed_words))



