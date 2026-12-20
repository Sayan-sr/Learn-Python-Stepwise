# find first repeating character 

word = input("enter a word: ").lower()

seen = set()

for ch in word:
    if ch in seen:
        print(ch)
        break

    else:
        seen.add(ch)

else:
    print(f"There is no such repeating character in {word}")