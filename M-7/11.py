# Python program to perform basic arithmetic operations

# Function for addition
def addition(a, b):
    return a + b

# Function for subtraction


def subtraction(a, b):
    return a - b

# Function for multiplication


def multiplication(a, b):
    return a * b

# Function for division


def division(a, b):
    if b == 0:
        return "Division by zero is not possible"
    return a / b


# Take input from the user
first_number = float(input("Enter the first number: "))
second_number = float(input("Enter the second number: "))

# Display results
print("Addition:", addition(first_number, second_number))
print("Subtraction:", subtraction(first_number, second_number))
print("Multiplication:", multiplication(first_number, second_number))
print("Division:", division(first_number, second_number))
