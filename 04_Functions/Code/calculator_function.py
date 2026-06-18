# calculator_function.py - Calculator Using Functions
# A complete calculator built with functions

print("=== Calculator Using Functions ===\n")

# Define calculator functions
def add(a, b):
    """Add two numbers"""
    return a + b

def subtract(a, b):
    """Subtract b from a"""
    return a - b

def multiply(a, b):
    """Multiply two numbers"""
    return a * b

def divide(a, b):
    """Divide a by b"""
    if b == 0:
        return "Error: Division by zero!"
    return a / b

def power(a, b):
    """Raise a to power b"""
    return a ** b

def modulus(a, b):
    """Return remainder of a divided by b"""
    if b == 0:
        return "Error: Division by zero!"
    return a % b

# Menu function
def show_menu():
    """Display calculator menu"""
    print("\n--- Calculator Menu ---")
    print("1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")
    print("5. Power (^)")
    print("6. Modulus (%)")
    print("7. Exit")

# Main calculator function
def run_calculator():
    """Run the calculator program"""
    while True:
        show_menu()
        choice = input("\nEnter your choice (1-7): ")
        
        if choice == "7":
            print("\nThank you for using the calculator!")
            break
        
        if choice not in ["1", "2", "3", "4", "5", "6"]:
            print("Invalid choice! Please enter 1-7.")
            continue
        
        # Get numbers from user
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Error: Please enter valid numbers!")
            continue
        
        # Perform calculation based on choice
        if choice == "1":
            result = add(num1, num2)
            operator = "+"
        elif choice == "2":
            result = subtract(num1, num2)
            operator = "-"
        elif choice == "3":
            result = multiply(num1, num2)
            operator = "*"
        elif choice == "4":
            result = divide(num1, num2)
            operator = "/"
        elif choice == "5":
            result = power(num1, num2)
            operator = "^"
        elif choice == "6":
            result = modulus(num1, num2)
            operator = "%"
        
        # Display result
        print(f"\n   {num1} {operator} {num2} = {result}")

# Run the calculator
run_calculator()

# Additional examples of using functions
print("\n--- Function Test Suite ---")
print("Testing individual functions:")
print(f"   add(10, 5)      = {add(10, 5)}")
print(f"   subtract(10, 5) = {subtract(10, 5)}")
print(f"   multiply(10, 5) = {multiply(10, 5)}")
print(f"   divide(10, 5)   = {divide(10, 5)}")
print(f"   divide(10, 0)   = {divide(10, 0)}")
print(f"   power(2, 3)     = {power(2, 3)}")
print(f"   modulus(10, 3)  = {modulus(10, 3)}")