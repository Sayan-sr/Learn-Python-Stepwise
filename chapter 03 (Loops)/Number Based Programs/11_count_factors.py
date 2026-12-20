# Count the total number of factors.

num = abs(int(input("enter a number: ")))

if num == 0:
    print("0 has infinitely many factors.")

else:
    count = 0

    for i in range(1, num+1):
        if num % i == 0:
            count += 1

    print(f"Number of factors: {count}")



# How many factors does 0 have?
# Zero has infinitely many factors because every non-zero integer divides zero exactly.


