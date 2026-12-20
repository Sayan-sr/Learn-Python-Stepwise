# Oldest Among Three People
# Input ages of 3 people.
# Print who is the oldest (handle equal ages properly).


p1, p2, p3 = map(int, input("enter ages with spaces: ").split())

if p1 == p2 == p3:
    print("All three are of the same age")

elif p1 >= p2 and p1 >= p3:
    if p1 == p2:
        print("Person 1 and Person 2 are the oldest")
    elif p1 == p3:
        print("Person 1 and Person 3 are the oldest")
    else:
        print("Person 1 is the oldest")

elif p2 >= p1 and p2 >= p3:
    if p2 == p3:
        print("Person 2 and Person 3 are the oldest")
    else:
        print("Person 2 is the oldest")

else:
    print("Person 3 is the oldest")