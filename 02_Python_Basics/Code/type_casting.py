# type_casting.py - Converting Between Data Types
# Type casting (type conversion) in Python

print("=== Python Type Casting ===\n")

# 1. Implicit Type Casting (Python does automatically)
print("1. Implicit Type Casting (automatic):")
x = 10    # int
y = 2.5   # float
result = x + y  # Python converts int to float automatically
print(f"   {x} (int) + {y} (float) = {result} (float)")
print(f"   Type of result: {type(result).__name__}")

# 2. int() conversion
print("\n2. int() - Convert to integer:")
print(f"   int(3.14)     = {int(3.14)}")
print(f"   int(7.9)      = {int(7.9)}")
print(f"   int(\"45\")     = {int('45')}")
print(f"   int(True)     = {int(True)}")
print(f"   int(False)    = {int(False)}")

# 3. float() conversion
print("\n3. float() - Convert to float:")
print(f"   float(5)      = {float(5)}")
print(f"   float(\"3.14\") = {float('3.14')}")
print(f"   float(True)   = {float(True)}")

# 4. str() conversion
print("\n4. str() - Convert to string:")
age = 25
message = "I am " + str(age) + " years old"
print(f"   str(123)      = '{str(123)}'")
print(f"   str(3.14)     = '{str(3.14)}'")
print(f"   str(True)     = '{str(True)}'")
print(f"   Message       = {message}")

# 5. bool() conversion
print("\n5. bool() - Convert to boolean:")
print(f"   bool(1)       = {bool(1)}")
print(f"   bool(0)       = {bool(0)}")
print(f"   bool(\"Hello\") = {bool('Hello')}")
print(f"   bool('')      = {bool('')}")
print(f"   bool([])      = {bool([])}")
print(f"   bool([1,2])    = {bool([1, 2])}")

# 6. list(), tuple(), set() conversion
print("\n6. Collection type conversion:")
text = "hello"
print(f"   list(\"{text}\")    = {list(text)}")
print(f"   tuple(\"{text}\")   = {tuple(text)}")
print(f"   set(\"{text}\")     = {set(text)}")

# 7. Common errors in casting
print("\n7. Common Casting Errors (what NOT to do):")
print("    int(\"Hello\")  -> ValueError")
print("    int(\"3.14\")   -> ValueError (use float first)")
print("    int(float(\"3.14\")) =", int(float("3.14")), "(correct way)")

# 8. Practical example: User age input
print("\n8. Practical Example:")
user_input = input("   Enter your birth year: ")
birth_year = int(user_input)
current_year = 2026
age = current_year - birth_year
print(f"   You are approximately {age} years old.")

print("\n=== End of Type Casting Tutorial ===")