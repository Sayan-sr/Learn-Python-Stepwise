sentence = input("enter a sentence: ")

updated_sentence = sentence.split()
updated_sentence = updated_sentence[::-1]
# print(updated_sentence)
print(" ".join(updated_sentence))