# match_case.py - Understanding match-case (Python 3.10+)
# A cleaner alternative to if-elif-else for pattern matching

print("=== Match-Case Statements ===\n")

# Example 1: Basic match-case
print("1. Basic match-case (day of week):")
day = 3
match day:
    case 1:
        print("   Monday")
    case 2:
        print("   Tuesday")
    case 3:
        print("   Wednesday")
    case 4:
        print("   Thursday")
    case 5:
        print("   Friday")
    case 6 | 7:  # Multiple values
        print("   Weekend!")
    case _:  # Default case
        print("   Invalid day")

# Example 2: Match with conditions (guards)
print("\n2. Match-case with conditions:")
score = 85
match score:
    case s if s >= 90:
        print(f"   {score} -> Grade: A+")
    case s if s >= 80:
        print(f"   {score} -> Grade: A")
    case s if s >= 70:
        print(f"   {score} -> Grade: B")
    case s if s >= 60:
        print(f"   {score} -> Grade: C")
    case _:
        print(f"   {score} -> Grade: F")

# Example 3: Match with strings
print("\n3. Match-case with strings:")
command = "start"
match command:
    case "start":
        print("   Starting the program...")
    case "stop":
        print("   Stopping the program...")
    case "pause":
        print("   Pausing the program...")
    case _:
        print(f"   Unknown command: {command}")

# Example 4: Match with tuples
print("\n4. Match-case with tuples:")
point = (0, 5)
match point:
    case (0, 0):
        print("   Point is at origin")
    case (0, y):
        print(f"   Point is on Y-axis at y = {y}")
    case (x, 0):
        print(f"   Point is on X-axis at x = {x}")
    case (x, y):
        print(f"   Point is at ({x}, {y})")
    case _:
        print("   Not a valid point")

# Example 5: Match with lists
print("\n5. Match-case with lists:")
items = ["apple", "banana"]
match items:
    case []:
        print("   Empty list")
    case [x]:
        print(f"   One item: {x}")
    case [x, y]:
        print(f"   Two items: {x} and {y}")
    case [x, y, z]:
        print(f"   Three items: {x}, {y}, {z}")
    case _:
        print(f"   {len(items)} items")

# Example 6: Simple calculator using match
print("\n6. Calculator using match-case:")
a = 10
b = 5
operator = "+"
match operator:
    case "+":
        print(f"   {a} + {b} = {a + b}")
    case "-":
        print(f"   {a} - {b} = {a - b}")
    case "*":
        print(f"   {a} * {b} = {a * b}")
    case "/":
        print(f"   {a} / {b} = {a / b}")
    case _:
        print("   Invalid operator")

print("\n=== End of Match-Case Tutorial ===")