# Factors of a Number
# A factor of a number is any number that divides it exactly, leaving a remainder of 0.

# In other words, if number % i == 0
# then i is a factor of that number.

num = int(input("enter a number: "))

factors_list = []

for i in range(1, num+1):
    if num % i == 0:
        factors_list.append(i)

print(factors_list)


# in another way to solve this problem 
number = int(input("enter a number: "))

for i in range(1, number+1):
    if num % i == 0:
        print(i)



# using √n Optimization
n = int(input("enter a number: "))

for i in range(1, int(n ** 0.5) + 1):
    if n % i == 0:
        print(i)

        if i != n // i:     # To prevent duplicates, suppose 6 is a factor of 36, and 36 / 6 = 6
            print(n // i)

# but the result for this code is not in sorted order 

# to make the result in sorted order we can also write this code like this 
nbr = int(input("enter a number: "))

large_factors =[]

for i in range(1, int(nbr ** 0.5) + 1):
    if nbr % i == 0:
        print(i)

        if i != nbr // i:
            large_factors.append(nbr // i)


for factor in reversed(large_factors):
    print(factor)


# Why do we only check till √n?
# Every factor larger than √n has a corresponding paired factor smaller than √n. Once we've checked all numbers up to √n, we've already discovered every possible factor pair. Checking beyond √n would only repeat work, so it is unnecessary.