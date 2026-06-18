# basic_calculator.py - Simple Calculator
# Performs basic arithmetic operations

print("=== Simple Calculator ===\n")

# Get two numbers from the user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("\n--- Results ---")
print(f"{num1} + {num2} = {num1 + num2}")     # Addition
print(f"{num1} - {num2} = {num1 - num2}")     # Subtraction
print(f"{num1} * {num2} = {num1 * num2}")     # Multiplication
print(f"{num1} / {num2} = {num1 / num2}")     # Division
print(f"{num1} // {num2} = {num1 // num2}")   # Floor division
print(f"{num1} % {num2} = {num1 % num2}")     # Modulus (remainder)
print(f"{num1} ** {num2} = {num1 ** num2}")   # Exponentiation (power)

# Special cases
print("\n--- Special Checks ---")
if num2 != 0:
    print(f"Division by {num2} is allowed ✓")
else:
    print("Division by zero is not allowed ✗")

if num1 == num2:
    print(f"Both numbers are equal ✓")
else:
    print(f"{num1} is greater" if num1 > num2 else f"{num2} is greater")

print("\nThank you for using the calculator!")