# input_output.py - Taking Input and Showing Output
# Using print() and input() functions

print("=== Python Input & Output ===\n")

# 1. Basic print() examples
print("1. Basic print() function:")
print("   Hello, World!")
print("   Welcome to Python!")
print()  # Empty line

# 2. Printing multiple items
print("2. Print multiple items:")
print("   Name:", "Alice", "Age:", 25)

# 3. Using separators
print("\n3. Custom separator:")
print("   apple", "banana", "cherry", sep=", ")
print("   1", "2", "3", sep=" - ")

# 4. Using end parameter
print("\n4. Custom end parameter (no newline):")
print("   Loading", end="")
print(".", end="")
print(".", end="")
print(". Done!")

# 5. Taking user input
print("\n5. Taking user input:")
name = input("   Enter your name: ")
print(f"   Hello, {name}! Nice to meet you.")

# 6. Input with numbers
print("\n6. Input with numbers:")
age = input("   Enter your age: ")
age = int(age)  # Convert string to integer
print(f"   Next year you will be {age + 1} years old.")

# 7. f-strings (formatted strings)
print("\n7. f-strings (formatting):")
city = "New York"
temperature = 72.5
print(f"   The temperature in {city} is {temperature}°F")

# 8. format() method
print("\n8. format() method:")
print("   My name is {} and I am {} years old.".format("Bob", 30))

# 9. String formatting with width
print("\n9. String formatting with width:")
price = 49.99
quantity = 3
print(f"   Price: ${price:>8.2f}")
print(f"   Quantity: {quantity:>5d}")
print(f"   Total:   ${price * quantity:>8.2f}")

# 10. Simple table using formatting
print("\n10. Simple Table:")
print(f"   {'Item':10s} {'Price':>8s} {'Qty':>4s}")
print(f"   {'-'*22}")
print(f"   {'Apple':10s} {'$1.50':>8s} {'5':>4s}")
print(f"   {'Banana':10s} {'$0.75':>8s} {'3':>4s}")

print("\n=== End of Input & Output Tutorial ===")