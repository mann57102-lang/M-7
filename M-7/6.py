# Python program to print a number pattern

# Get the number of rows from the user
rows = int(input("Enter the number of rows: "))

# Outer loop
for i in range(1, rows + 1):

    # Inner loop
    for j in range(1, i + 1):
        print(j, end=" ")

    # Move to the next line
    print()
