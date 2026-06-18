# return_values.py - Understanding Return Values in Python
# Functions can return data back to the caller

print("=== Return Values ===\n")

# 1. Function returning a single value
print("1. Return a single value:")
def square(n):
    return n * n

result = square(5)
print(f"   square(5) = {result}")

# 2. Function returning multiple values (as tuple)
print("\n2. Return multiple values:")
def min_max(numbers):
    """Return minimum and maximum from a list"""
    return min(numbers), max(numbers)

lowest, highest = min_max([10, 3, 7, 15, 8, 2])
print(f"   List: [10, 3, 7, 15, 8, 2]")
print(f"   Minimum: {lowest}, Maximum: {highest}")

# 3. Function returning a list
print("\n3. Return a list:")
def get_even_numbers(limit):
    """Return all even numbers from 0 to limit"""
    evens = []
    for i in range(0, limit + 1, 2):
        evens.append(i)
    return evens

result = get_even_numbers(10)
print(f"   Even numbers up to 10: {result}")

# 4. Function returning a dictionary
print("\n4. Return a dictionary:")
def create_student(name, marks):
    """Create a student record"""
    grade = "A" if marks >= 80 else "B" if marks >= 60 else "C"
    return {
        "name": name,
        "marks": marks,
        "grade": grade,
        "passed": marks >= 40
    }

student = create_student("Alice", 85)
print(f"   Student record: {student}")

# 5. Return vs Print
print("\n5. Return vs Print (important difference):")
def add_and_print(a, b):
    """This function PRINTS the result"""
    print(f"   Inside function: {a} + {b} = {a + b}")

def add_and_return(a, b):
    """This function RETURNS the result"""
    return a + b

x = add_and_print(10, 5)    # Shows output
print(f"   x = {x}")         # x is None! (no return)

y = add_and_return(10, 5)   # No output shown
print(f"   y = {y}")         # y has the value

# 6. Early return
print("\n6. Early return (stop function early):")
def check_age(age):
    """Check if person is eligible"""
    if age < 0:
        return "Invalid age"  # Early return
    if age < 18:
        return f"Minor ({age})"
    if age < 65:
        return f"Adult ({age})"
    return f"Senior ({age})"

print(f"   check_age(-5)  = {check_age(-5)}")
print(f"   check_age(15)  = {check_age(15)}")
print(f"   check_age(25)  = {check_age(25)}")
print(f"   check_age(70)  = {check_age(70)}")

# 7. Returning None
print("\n7. Returning None (nothing):")
def no_return():
    pass  # Function with no return

def explicit_none():
    return None  # Explicitly return nothing

print(f"   no_return()    = {no_return()}")
print(f"   explicit_none() = {explicit_none()}")

# 8. Chaining function calls
print("\n8. Chaining function calls:")
def double(n):
    return n * 2

def add_ten(n):
    return n + 10

def halve(n):
    return n // 2

result = halve(add_ten(double(5)))
print(f"   halve(add_ten(double(5))) = {result}")
# Step by step: double(5)=10, add_ten(10)=20, halve(20)=10

print("\n=== End of Return Values Tutorial ===")