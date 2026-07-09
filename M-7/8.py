# Python program to check whether a number is prime

# Get input from the user
number = int(input("Enter a number: "))

is_prime = True

# Numbers less than 2 are not prime
if number < 2:
    is_prime = False
else:
    # Check divisibility
    for divisor in range(2, int(number / 2) + 1):
        if number % divisor == 0:
            is_prime = False
            break

# Display result
if is_prime:
    print(number, "is a prime number.")
else:
    print(number, "is not a prime number.")
