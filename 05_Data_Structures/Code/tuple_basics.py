# tuple_basics.py - Understanding Python Tuples
# Tuples are ordered, unchangeable collections

print("=== Tuple Basics ===\n")

# 1. Creating tuples
print("1. Creating tuples:")
colors = ("red", "green", "blue")
numbers = (1, 2, 3, 4, 5)
mixed = (42, "hello", 3.14, True)
single_item = ("apple",)  # Comma is needed!

print(f"   colors:       {colors}")
print(f"   numbers:      {numbers}")
print(f"   mixed:        {mixed}")
print(f"   single_item:  {single_item}")

# 2. Accessing tuple elements
print("\n2. Accessing elements:")
print(f"   First color:   {colors[0]}")
print(f"   Last color:    {colors[-1]}")
print(f"   colors[0:2]:   {colors[0:2]}")

# 3. Tuple unpacking
print("\n3. Tuple unpacking:")
person = ("Alice", 25, "Engineer")
name, age, job = person
print(f"   Name: {name}, Age: {age}, Job: {job}")

# 4. Tuples are immutable
print("\n4. Tuples are immutable (cannot change):")
print("    colors[0] = 'yellow'  # This would cause an error!")

# 5. Tuple methods
print("\n5. Tuple methods:")
print(f"   Length: {len(colors)}")
print(f"   Count of 'red': {colors.count('red')}")
print(f"   Index of 'blue': {colors.index('blue')}")

# 6. Looping through tuples
print("\n6. Looping through tuples:")
for color in colors:
    print(f"   Color: {color}")

# 7. Practical examples
print("\n7. Practical examples:")

# Coordinates
point = (10, 20)
x, y = point
print(f"   Point: ({x}, {y})")

# Days of week
days = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
print(f"   Weekdays: {days[0:5]}")
print(f"   Weekend:  {days[5:]}")

print("\n=== End of Tuple Basics Tutorial ===")