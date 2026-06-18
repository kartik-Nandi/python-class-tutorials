# while_loop.py - Understanding while loops in Python
# While loops run as long as a condition is True

print("=== While Loops ===\n")

# Example 1: Basic while loop
print("1. Basic while loop (count to 5):")
count = 1
while count <= 5:
    print(f"   Count: {count}")
    count += 1  # Important: update the variable!

# Example 2: User input loop
print("\n2. User input loop (type 'quit' to stop):")
user_input = ""
while user_input != "quit":
    user_input = input("   Enter something (or 'quit' to exit): ")
    if user_input != "quit":
        print(f"   You entered: {user_input}")

# Example 3: Sum until limit
print("\n3. Sum numbers until total > 50:")
total = 0
num = 1
while total <= 50:
    total += num
    num += 1
print(f"   Final total: {total}")
print(f"   Numbers added: {num - 1}")

# Example 4: Factorial calculation
print("\n4. Calculate factorial using while:")
n = 5
factorial = 1
i = 1
while i <= n:
    factorial *= i
    i += 1
print(f"   {n}! = {factorial}")

# Example 5: While with else
print("\n5. While loop with else clause:")
num = 3
while num > 0:
    print(f"   {num}")
    num -= 1
else:
    print("   Loop finished naturally!")

# Example 6: Number guessing (simple)
print("\n6. Simple number doubling:")
number = 1
while number < 100:
    print(f"   {number}")
    number *= 2
print(f"   Stopped at {number}")

# Example 7: Password checker
print("\n7. Password checker:")
password = "python123"
attempt = ""
tries = 0
while attempt != password and tries < 3:
    attempt = input("   Enter password: ")
    tries += 1
    if attempt == password:
        print("   Access granted! ")
    else:
        remaining = 3 - tries
        if remaining > 0:
            print(f"   Wrong! {remaining} attempt(s) left")
        else:
            print("   Access denied! ")

print("\n=== End of While Loop Tutorial ===")