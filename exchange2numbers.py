# Get input from the user
num1 = input("Enter the first number: ")
num2 = input("Enter the second number: ")

# Display original values
print(f"Before swapping: num1 = {num1}, num2 = {num2}")

# Swap the values
num1, num2 = num2, num1

# Display swapped values
print(f"After swapping: num1 = {num1}, num2 = {num2}")