# set_basics.py - Understanding Python Sets
# Sets are unordered collections of unique items

print("=== Set Basics ===\n")

# 1. Creating sets
print("1. Creating sets:")
fruits = {"apple", "banana", "cherry", "apple", "banana"}  # Duplicates removed
numbers = {1, 2, 3, 4, 5}
empty_set = set()  # {} creates empty dict, not set!

print(f"   fruits:       {fruits}")
print(f"   numbers:      {numbers}")
print(f"   empty_set:    {empty_set}")
print(f"   (Notice duplicates are automatically removed)")

# 2. Adding and removing
print("\n2. Adding and removing items:")
fruits.add("mango")
print(f"   After add('mango'): {fruits}")

fruits.remove("banana")
print(f"   After remove('banana'): {fruits}")

# 3. Set operations
print("\n3. Set operations:")
a = {1, 2, 3, 4, 5}
b = {4, 5, 6, 7, 8}

print(f"   Set A: {a}")
print(f"   Set B: {b}")
print(f"   Union (A | B):         {a | b}")
print(f"   Intersection (A & B):  {a & b}")
print(f"   Difference (A - B):    {a - b}")

# 4. Removing duplicates from list
print("\n4. Removing duplicates from a list:")
numbers_with_dupes = [1, 2, 2, 3, 3, 3, 4, 5, 5]
unique_numbers = list(set(numbers_with_dupes))
print(f"   Original: {numbers_with_dupes}")
print(f"   Unique:   {unique_numbers}")

# 5. Looping through sets
print("\n5. Looping through sets:")
for fruit in fruits:
    print(f"   - {fruit}")

print("\n=== End of Set Basics Tutorial ===")