# recursion.py - Understanding Recursion in Python
# A function that calls itself

print("=== Recursion ===\n")

# 1. Countdown - Simple recursion
print("1. Countdown using recursion:")
def countdown(n):
    """Count down from n to 1"""
    if n <= 0:  # Base case - stop here
        print("   Go!")
        return
    print(f"   {n}")
    countdown(n - 1)  # Recursive call

countdown(5)

# 2. Factorial using recursion
print("\n2. Factorial using recursion:")
def factorial(n):
    """
    Calculate n! (n factorial)
    Formula: n! = n * (n-1) * (n-2) * ... * 1
    Example: 5! = 5 * 4 * 3 * 2 * 1 = 120
    """
    if n <= 1:  # Base case
        return 1
    return n * factorial(n - 1)  # Recursive case

for i in range(1, 7):
    print(f"   {i}! = {factorial(i)}")

# 3. Fibonacci sequence
print("\n3. Fibonacci sequence:")
def fibonacci(n):
    """
    Return nth Fibonacci number
    Sequence: 0, 1, 1, 2, 3, 5, 8, 13, 21, ...
    Each number is sum of previous two
    """
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

print("   Fibonacci(0 to 10):")
for i in range(11):
    print(f"   F({i}) = {fibonacci(i)}")

# 4. Sum of a list using recursion
print("\n4. Sum of list using recursion:")
def sum_list(numbers):
    """Add all numbers in a list"""
    if not numbers:  # Empty list
        return 0
    return numbers[0] + sum_list(numbers[1:])

my_list = [1, 2, 3, 4, 5]
print(f"   Sum of {my_list} = {sum_list(my_list)}")

# 5. Power calculation using recursion
print("\n5. Power calculation using recursion:")
def power(base, exponent):
    """Calculate base raised to exponent"""
    if exponent == 0:
        return 1
    return base * power(base, exponent - 1)

print(f"   2^5  = {power(2, 5)}")
print(f"   3^4  = {power(3, 4)}")
print(f"   10^3 = {power(10, 3)}")

# 6. Palindrome check using recursion
print("\n6. Palindrome check:")
def is_palindrome(text):
    """Check if text reads same forwards and backwards"""
    text = text.lower().replace(" ", "")  # Clean text
    if len(text) <= 1:
        return True
    if text[0] != text[-1]:
        return False
    return is_palindrome(text[1:-1])

words = ["racecar", "hello", "madam", "python", "level"]
for word in words:
    result = is_palindrome(word)
    print(f"   '{word}' -> {'Palindrome' if result else 'Not palindrome'}")

# 7. Recursion vs Loop (comparison)
print("\n7. Recursion vs Loop - Sum to n:")
def sum_recursive(n):
    if n <= 0:
        return 0
    return n + sum_recursive(n - 1)

def sum_loop(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total

n = 10
print(f"   Sum 1 to {n}:")
print(f"     Recursive: {sum_recursive(n)}")
print(f"     Loop:      {sum_loop(n)}")

print("\n=== End of Recursion Tutorial ===")