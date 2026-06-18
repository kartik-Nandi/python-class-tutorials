# for_loop.py - Understanding for loops in Python
# Loops let us repeat actions

print("=== For Loops ===\n")

# Example 1: Loop through a list
print("1. Loop through a list:")
fruits = ["apple", "banana", "cherry", "mango"]
for fruit in fruits:
    print(f"   I like {fruit}")

# Example 2: Loop with range()
print("\n2. Loop with range():")
print("   Numbers 1 to 5:")
for i in range(1, 6):
    print(f"   {i}")

# Example 3: Loop with index
print("\n3. Loop with index (enumerate):")
colors = ["red", "green", "blue", "yellow"]
for index, color in enumerate(colors):
    print(f"   {index + 1}. {color}")

# Example 4: Loop through a string
print("\n4. Loop through a string:")
word = "PYTHON"
for letter in word:
    print(f"   {letter}", end=" ")
print()

# Example 5: Loop with step
print("\n5. Range with step:")
print("   Even numbers 2 to 10:")
for num in range(2, 11, 2):
    print(f"   {num}", end=" ")
print()

# Example 6: Nested loops
print("\n6. Nested loops (multiplication table):")
for i in range(1, 4):
    for j in range(1, 4):
        print(f"   {i} × {j} = {i * j:2d}", end="  ")
    print()

# Example 7: Loop through dictionary
print("\n7. Loop through dictionary:")
student = {"name": "Alice", "age": 20, "grade": "A"}
for key, value in student.items():
    print(f"   {key}: {value}")

# Example 8: Sum with loop
print("\n8. Calculate sum using loop:")
numbers = [10, 20, 30, 40, 50]
total = 0
for num in numbers:
    total += num
print(f"   Sum of {numbers} = {total}")
print(f"   Average = {total / len(numbers)}")

print("\n=== End of For Loop Tutorial ===")