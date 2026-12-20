# Custom Range Generator

def my_range(start, end):
    i = start
    while i < end:
        yield i
        i += 1

for i in my_range(3, 7):
    print(i)