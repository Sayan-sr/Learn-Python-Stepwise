# Prime Number 
# A Prime number is a number greater than 1 and has only 2 factors, 1 and itself.
# If a number has any other divisor, then it is not Prime.

num = int(input("enter a number: "))

if num <= 1:
    print("Not Prime")

else:
    is_prime = True

    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break

    if is_prime:
        print(f"{num} is a Prime number")

    else:
        print(f"{num} is not a Prime Number")




# Another way to solve it 
# (√n Optimization)
number = int(input("enter a number: "))

if number <= 1:
    print("not prime")

else:
    is_prime = True

    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            is_prime = False
            break

    if is_prime:
        print(f"{number} is a prime number")

    else:
        print(f"{number} is not a prime number")


# interview question 
# Every factor greater than √N has a corresponding factor smaller than or equal to √N. Therefore, if no divisor is found up to √N, no divisor can exist beyond √N, so the number is prime.