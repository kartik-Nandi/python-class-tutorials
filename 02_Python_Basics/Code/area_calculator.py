# area_calculator.py - Calculate Area of Different Shapes
# Uses formulas to find area of common shapes

import math

print("=== Area Calculator ===\n")

print("Select a shape:")
print("1. Circle")
print("2. Rectangle")
print("3. Triangle")
print("4. Square")

choice = input("\nEnter your choice (1-4): ")

if choice == "1":
    # Circle area = π * r²
    radius = float(input("Enter radius of the circle: "))
    area = math.pi * radius ** 2
    print(f"\nArea of circle with radius {radius} = {area:.2f}")
    print(f"(using π = {math.pi:.4f})")

elif choice == "2":
    # Rectangle area = length * width
    length = float(input("Enter length of rectangle: "))
    width = float(input("Enter width of rectangle: "))
    area = length * width
    print(f"\nArea of rectangle ({length} × {width}) = {area:.2f}")

elif choice == "3":
    # Triangle area = 0.5 * base * height
    base = float(input("Enter base of triangle: "))
    height = float(input("Enter height of triangle: "))
    area = 0.5 * base * height
    print(f"\nArea of triangle (base={base}, height={height}) = {area:.2f}")

elif choice == "4":
    # Square area = side²
    side = float(input("Enter side length of square: "))
    area = side ** 2
    print(f"\nArea of square with side {side} = {area:.2f}")

else:
    print("\nInvalid choice. Please enter a number from 1 to 4.")

print("\nThank you for using the Area Calculator!")