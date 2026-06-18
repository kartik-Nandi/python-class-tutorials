# break_continue.py - Understanding break and continue
# Control loop execution with break and continue

print("=== Break and Continue ===\n")

# 1. Break - Exit loop completely
print("1. Break - Stop loop when condition met:")
print("   Finding number 5 in range 1-10:")
for i in range(1, 11):
    if i == 5:
        print(f"   Found {i}! Breaking out of loop.")
        break
    print(f"   {i}", end=" ")
print("\n   (Loop stopped at 5)")

# 2. Continue - Skip current iteration
print("\n2. Continue - Skip even numbers:")
print("   Odd numbers from 1 to 10:")
for i in range(1, 11):
    if i % 2 == 0:
        continue  # Skip even numbers
    print(f"   {i}", end=" ")
print()

# 3. Break in while loop
print("\n3. Break in while loop:")
num = 1
while True:  # Infinite loop (intentional)
    print(f"   {num}", end=" ")
    if num >= 5:
        print(f"\n   Reached {num}, breaking!")
        break
    num += 1

# 4. Continue in while loop
print("\n4. Continue - Skip numbers divisible by 3:")
num = 0
while num < 10:
    num += 1
    if num % 3 == 0:
        continue  # Skip multiples of 3
    print(f"   {num}", end=" ")
print()

# 5. Break with nested loops
print("\n5. Break in nested loops:")
for row in range(1, 4):
    for col in range(1, 4):
        if row * col > 4:
            print(f"   Breaking at {row}×{col}")
            break
        print(f"   {row}×{col} = {row * col}")

# 6. Practical: Skip bad data
print("\n6. Skip negative numbers:")
numbers = [10, -5, 20, -8, 30, -2, 40]
print(f"   Original: {numbers}")
print("   Positive numbers:")
for n in numbers:
    if n < 0:
        continue  # Skip negative
    print(f"   {n}", end=" ")
print()

# 7. Practical: Find first match
print("\n7. Find first vowel in a word:")
word = "python"
vowels = "aeiou"
for letter in word:
    if letter in vowels:
        print(f"   First vowel in '{word}' is '{letter}'")
        break
else:
    print(f"   No vowels found in '{word}'")

print("\n=== End of Break/Continue Tutorial ===")