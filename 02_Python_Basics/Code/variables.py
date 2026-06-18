# variables.py - Understanding Python Variables
# Variables are containers for storing data values

print("=== Python Variables ===\n")

# 1. Creating variables (no need to declare type)
name = "Alice"       # String
age = 25             # Integer
height = 5.6         # Float
is_student = True    # Boolean

print("1. Basic Variables:")
print(f"   name = {name}")
print(f"   age = {age}")
print(f"   height = {height}")
print(f"   is_student = {is_student}")

# 2. Variable naming rules
print("\n2. Variable Naming Rules:")
print("    Must start with a letter or underscore")
print("    Cannot start with a number")
print("    Can only contain letters, numbers, underscores")
print("    Case-sensitive (Name and name are different)")

# 3. Multiple assignment
print("\n3. Multiple Assignment:")
x, y, z = 10, 20, 30
print(f"   x = {x}, y = {y}, z = {z}")

# 4. Same value to multiple variables
a = b = c = 100
print(f"\n4. Same Value to Multiple Variables:")
print(f"   a = {a}, b = {b}, c = {c}")

# 5. Swapping variables
print("\n5. Swapping Variables (Python trick):")
p = 5
q = 10
print(f"   Before: p = {p}, q = {q}")
p, q = q, p
print(f"   After:  p = {p}, q = {q}")

# 6. Variable types can change
print("\n6. Dynamic Typing (type can change):")
value = 42
print(f"   value = {value} (type: {type(value).__name__})")
value = "Hello"
print(f"   value = {value} (type: {type(value).__name__})")

# 7. Checking variable type
print("\n7. Checking Variable Type:")
score = 95.5
print(f"   score = {score}")
print(f"   type of score is: {type(score)}")

print("\n=== End of Variables Tutorial ===")