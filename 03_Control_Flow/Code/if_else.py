# if_else.py - Understanding if, elif, else statements
# Control flow: making decisions in code

print("=== If-Else Statements ===\n")

# Example 1: Simple if
print("1. Simple if statement:")
age = 18
if age >= 18:
    print("   You are an adult.")

# Example 2: if-else
print("\n2. if-else statement:")
temperature = 30
if temperature > 25:
    print("   It's a hot day! ")
else:
    print("   It's a cool day! ")

# Example 3: if-elif-else
print("\n3. if-elif-else (multiple conditions):")
marks = 85
if marks >= 90:
    grade = "A+"
elif marks >= 80:
    grade = "A"
elif marks >= 70:
    grade = "B"
elif marks >= 60:
    grade = "C"
else:
    grade = "F"

print(f"   Marks: {marks}")
print(f"   Grade: {grade}")

# Example 4: Nested if
print("\n4. Nested if statements:")
num = 15
if num > 0:
    print(f"   {num} is positive")
    if num % 2 == 0:
        print(f"   {num} is even")
    else:
        print(f"   {num} is odd")
else:
    print(f"   {num} is non-positive")

# Example 5: Multiple conditions with and/or
print("\n5. Multiple conditions (and / or):")
height = 5.5
weight = 70
if height > 5.0 and weight > 50:
    print("   You meet the height AND weight requirements")

day = "Saturday"
if day == "Saturday" or day == "Sunday":
    print("   It's the weekend! 🎉")

# Example 6: User input with if-else
print("\n6. Practical example - Check voting eligibility:")
user_age = int(input("   Enter your age: "))
if user_age >= 18:
    print("   You are eligible to vote! ")
else:
    years_left = 18 - user_age
    print(f"   You can vote in {years_left} year(s).")

# Example 7: Ternary operator (short if-else)
print("\n7. Ternary operator (one-line if-else):")
x = 10
result = "Even" if x % 2 == 0 else "Odd"
print(f"   {x} is {result}")

print("\n=== End of If-Else Tutorial ===")