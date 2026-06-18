# basic_function.py - Understanding Functions in Python
# Functions are reusable blocks of code

print("=== Basic Functions ===\n")

# 1. Simple function (no parameters)
def greet():
    """This function prints a greeting"""
    print("   Hello! Welcome to Python functions.")

print("1. Simple function call:")
greet()  # Call the function
greet()  # Can call again

# 2. Function with parameters
print("\n2. Function with parameters:")
def greet_person(name):
    """Greet a person by name"""
    print(f"   Hello, {name}! Nice to meet you!")

greet_person("Alice")
greet_person("Bob")

# 3. Function with multiple parameters
print("\n3. Function with multiple parameters:")
def introduce(name, age, city):
    """Introduce a person with details"""
    print(f"   I'm {name}, {age} years old, from {city}.")

introduce("Charlie", 25, "New York")
introduce("Diana", 22, "London")

# 4. Docstrings (function documentation)
print("\n4. Function documentation (docstring):")
def add(a, b):
    """
    Add two numbers together.
    
    Args:
        a: First number
        b: Second number
    
    Returns:
        Sum of a and b
    """
    return a + b

help(add)  # Shows the docstring
print(f"\n   5 + 3 = {add(5, 3)}")

# 5. Default parameter values
print("\n5. Default parameter values:")
def power(base, exponent=2):
    """Raise base to given exponent (default: square)"""
    return base ** exponent

print(f"   power(5)    = {power(5)}")       # Uses default exponent=2
print(f"   power(5, 3) = {power(5, 3)}")    # Uses exponent=3

# 6. Keyword arguments
print("\n6. Keyword arguments:")
def create_profile(name, age, city):
    print(f"   Profile: {name}, {age} yrs, {city}")

create_profile(age=30, city="Paris", name="Eve")  # Order doesn't matter

# 7. Function calling another function
print("\n7. Function calling another function:")
def square(n):
    return n * n

def print_square(n):
    result = square(n)
    print(f"   Square of {n} is {result}")

print_square(7)
print_square(12)

print("\n=== End of Basic Functions Tutorial ===")