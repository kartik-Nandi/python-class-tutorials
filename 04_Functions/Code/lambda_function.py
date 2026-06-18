# lambda_function.py - Understanding Lambda (Anonymous) Functions
# Small, one-line functions without a name

print("=== Lambda Functions ===\n")

# 1. Basic lambda function
print("1. Basic lambda (square a number):")
square = lambda x: x * x
print(f"   square(5) = {square(5)}")
print(f"   square(8) = {square(8)}")

# 2. Lambda with multiple parameters
print("\n2. Lambda with multiple parameters:")
add = lambda a, b: a + b
print(f"   add(10, 5) = {add(10, 5)}")

# 3. Lambda vs regular function
print("\n3. Lambda vs Regular function:")
# Regular function
def multiply(x, y):
    return x * y

# Lambda equivalent
multiply_lambda = lambda x, y: x * y

print(f"   Regular:  multiply(4, 5) = {multiply(4, 5)}")
print(f"   Lambda:   multiply_lambda(4, 5) = {multiply_lambda(4, 5)}")

# 4. Lambda with sorted()
print("\n4. Lambda with sorted() - Sort by age:")
people = [
    ("Alice", 25),
    ("Bob", 20),
    ("Charlie", 30),
    ("Diana", 22)
]
sorted_by_age = sorted(people, key=lambda person: person[1])
for name, age in sorted_by_age:
    print(f"   {name}: {age}")

# 5. Lambda with filter()
print("\n5. Lambda with filter() - Get even numbers:")
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(f"   Original: {numbers}")
print(f"   Even:     {even_numbers}")

# 6. Lambda with map()
print("\n6. Lambda with map() - Convert to uppercase:")
names = ["alice", "bob", "charlie"]
upper_names = list(map(lambda name: name.upper(), names))
print(f"   Original: {names}")
print(f"   Uppercase: {upper_names}")

# 7. Lambda with map() - Double all numbers
print("\n7. Lambda with map() - Double numbers:")
numbers = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: x * 2, numbers))
print(f"   Original: {numbers}")
print(f"   Doubled:  {doubled}")

# 8. Conditional lambda
print("\n8. Conditional lambda:")
check_sign = lambda x: "Positive" if x > 0 else "Negative" if x < 0 else "Zero"
print(f"   check_sign(5)  = {check_sign(5)}")
print(f"   check_sign(-3) = {check_sign(-3)}")
print(f"   check_sign(0)  = {check_sign(0)}")

# 9. Lambda list sorting with condition
print("\n9. Sort strings by length:")
fruits = ["apple", "kiwi", "watermelon", "banana", "grape"]
sorted_fruits = sorted(fruits, key=lambda x: len(x))
print(f"   Original: {fruits}")
print(f"   Sorted by length: {sorted_fruits}")

# 10. Using lambda without assigning to variable
print("\n10. Lambda used directly:")
print(f"    (lambda x, y: x ** y)(2, 3) = {(lambda x, y: x ** y)(2, 3)}")

print("\n=== End of Lambda Functions Tutorial ===")