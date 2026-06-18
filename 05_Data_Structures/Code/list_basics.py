# list_basics.py - Understanding Python Lists
# Lists are ordered, changeable collections

print("=== List Basics ===\n")

# 1. Creating lists
print("1. Creating lists:")
fruits = ["apple", "banana", "cherry", "mango"]
numbers = [5, 10, 15, 20, 25]
mixed = [42, "hello", 3.14, True]
empty_list = []

print(f"   fruits:     {fruits}")
print(f"   numbers:    {numbers}")
print(f"   mixed:      {mixed}")
print(f"   empty_list: {empty_list}")

# 2. Accessing elements
print("\n2. Accessing elements:")
print(f"   First fruit:  {fruits[0]}")
print(f"   Third fruit:  {fruits[2]}")
print(f"   Last fruit:   {fruits[-1]}")

# 3. Slicing lists
print("\n3. Slicing lists:")
print(f"   fruits[1:3]:    {fruits[1:3]}")
print(f"   fruits[:2]:     {fruits[:2]}")
print(f"   fruits[2:]:     {fruits[2:]}")
print(f"   fruits[::-1]:   {fruits[::-1]}")

# 4. Modifying lists
print("\n4. Modifying lists:")
fruits[1] = "orange"
print(f"   After change: {fruits}")

fruits.append("grape")
print(f"   After append: {fruits}")

fruits.insert(2, "kiwi")
print(f"   After insert: {fruits}")

# 5. Removing elements
print("\n5. Removing elements:")
fruits.remove("kiwi")
print(f"   After remove('kiwi'): {fruits}")

popped = fruits.pop()
print(f"   Popped item: {popped}")
print(f"   After pop(): {fruits}")

# 6. List operations
print("\n6. List operations:")
a = [1, 2, 3]
b = [4, 5, 6]
print(f"   {a} + {b} = {a + b}")
print(f"   {a} * 3 = {a * 3}")
print(f"   Length of fruits: {len(fruits)}")

# 7. Looping through lists
print("\n7. Looping through lists:")
for fruit in fruits:
    print(f"   - {fruit}")

# 8. List methods
print("\n8. Common list methods:")
scores = [85, 92, 78, 95, 88]
print(f"   scores: {scores}")
print(f"   sum: {sum(scores)}")
print(f"   max: {max(scores)}")
print(f"   min: {min(scores)}")
print(f"   sorted: {sorted(scores)}")

print("\n=== End of List Basics Tutorial ===")