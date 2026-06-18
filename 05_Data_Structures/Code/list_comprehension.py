# list_comprehension.py - Understanding List Comprehensions
# Concise way to create lists in Python

print("=== List Comprehensions ===\n")

# 1. Basic list comprehension
print("1. Basic comprehension (squares):")
squares = [x**2 for x in range(1, 6)]
print(f"   [x**2 for x in range(1, 6)] = {squares}")

# 2. Traditional loop vs comprehension
print("\n2. Loop vs Comprehension:")
# Traditional way
evens_loop = []
for i in range(10):
    if i % 2 == 0:
        evens_loop.append(i)

# Comprehension way
evens_comp = [i for i in range(10) if i % 2 == 0]

print(f"   Traditional loop:   {evens_loop}")
print(f"   Comprehension:      {evens_comp}")

# 3. With condition
print("\n3. Comprehension with condition:")
even_squares = [x**2 for x in range(1, 11) if x % 2 == 0]
print(f"   Squares of evens: {even_squares}")

# 4. With multiple loops
print("\n4. Comprehension with multiple loops:")
pairs = [(x, y) for x in [1, 2] for y in ['a', 'b']]
print(f"   All pairs: {pairs}")

# 5. String transformation
print("\n5. String transformation:")
words = ["hello", "world", "python", "code"]
upper_words = [word.upper() for word in words]
print(f"   Original: {words}")
print(f"   Uppercase: {upper_words}")

# 6. Filter with condition
print("\n6. Filtering with comprehension:")
numbers = [5, 12, 17, 24, 35, 42, 53]
divisible_by_3 = [n for n in numbers if n % 3 == 0]
print(f"   Numbers: {numbers}")
print(f"   Divisible by 3: {divisible_by_3}")

print("\n=== End of List Comprehension Tutorial ===")