# Python program to find the factorial of a number using recursion

def factorial(number):
    # Base case
    if number <= 1:
        return 1

    # Recursive case
    return number * factorial(number - 1)


# Get input from the user
value = int(input("Enter a number: "))

# Check the number and display the result
if value < 0:
    print("Factorial is not defined for negative numbers.")
else:
    answer = factorial(value)
    print(f"The factorial of {value} is {answer}")
