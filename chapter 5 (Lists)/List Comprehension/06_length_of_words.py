# create a list of lengths of each word 

words = ["Sayan", "Disha", "Rahul"]

length_of_words = [len(x) for x in words]

print(length_of_words)


# without comprehension 
lengths = []

for x in words:
    lengths.append(len(x))

print(lengths)