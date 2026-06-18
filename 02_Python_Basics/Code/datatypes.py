# datatypes.py - Understanding Python Data Types
# Python has many built-in data types

print("=== Python Data Types ===\n")

# 1. Numeric Types
print("1. Numeric Types:")
integer_num = 42           # int
float_num = 3.14           # float
complex_num = 2 + 3j       # complex

print(f"   int:    {integer_num} -> type: {type(integer_num).__name__}")
print(f"   float:  {float_num} -> type: {type(float_num).__name__}")
print(f"   complex: {complex_num} -> type: {type(complex_num).__name__}")

# 2. Text Type
print("\n2. Text Type (String):")
text = "Hello, Python!"
single_quote = 'Single quotes work too'
multi_line = """This is
a multi-line
string"""

print(f"   text: {text}")
print(f"   single_quote: {single_quote}")
print(f"   multi_line: {multi_line}")

# 3. Boolean Type
print("\n3. Boolean Type:")
is_true = True
is_false = False
print(f"   is_true  = {is_true}")
print(f"   is_false = {is_false}")
print(f"   10 > 5 is: {10 > 5}")
print(f"   3 == 7 is: {3 == 7}")

# 4. List (ordered, changeable, allows duplicates)
print("\n4. List (mutable, ordered):")
fruits = ["apple", "banana", "cherry", "apple"]
print(f"   fruits = {fruits}")
print(f"   first fruit: {fruits[0]}")
fruits[1] = "orange"  # Change item
print(f"   after change: {fruits}")

# 5. Tuple (ordered, unchangeable)
print("\n5. Tuple (immutable, ordered):")
colors = ("red", "green", "blue")
print(f"   colors = {colors}")
print(f"   second color: {colors[1]}")

# 6. Dictionary (key-value pairs)
print("\n6. Dictionary (key-value pairs):")
student = {
    "name": "John",
    "age": 20,
    "grade": "A"
}
print(f"   student = {student}")
print(f"   name: {student['name']}")
print(f"   age:  {student['age']}")

# 7. Set (unordered, unique items)
print("\n7. Set (unique items, unordered):")
unique_numbers = {1, 2, 3, 2, 1, 4}
print(f"   unique_numbers = {unique_numbers}")
print("   (duplicates are automatically removed)")

# 8. None Type
print("\n8. None Type (nothing):")
nothing = None
print(f"   nothing = {nothing}")
print(f"   type: {type(nothing).__name__}")

print("\n=== End of Data Types Tutorial ===")