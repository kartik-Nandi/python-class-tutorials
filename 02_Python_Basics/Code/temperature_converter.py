# temperature_converter.py - Temperature Converter
# Converts between Celsius and Fahrenheit

print("=== Temperature Converter ===\n")

print("Choose conversion type:")
print("1. Celsius to Fahrenheit")
print("2. Fahrenheit to Celsius")

choice = input("\nEnter your choice (1 or 2): ")

if choice == "1":
    # Celsius to Fahrenheit
    celsius = float(input("Enter temperature in Celsius: "))
    fahrenheit = (celsius * 9/5) + 32
    print(f"\n{celsius}°C = {fahrenheit}°F")

elif choice == "2":
    # Fahrenheit to Celsius
    fahrenheit = float(input("Enter temperature in Fahrenheit: "))
    celsius = (fahrenheit - 32) * 5/9
    print(f"\n{fahrenheit}°F = {celsius}°C")

else:
    print("\nInvalid choice. Please enter 1 or 2.")

# Show common temperatures
print("\n--- Common Temperature References ---")
print(f"Water freezes: 0°C = 32°F")
print(f"Room temp:    ~22°C = ~71.6°F")
print(f"Body temp:    37°C = 98.6°F")
print(f"Water boils:  100°C = 212°F")

print("\nThank you for using the Temperature Converter!")