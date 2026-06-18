# version_check.py - Check Python Environment Setup
# This script checks if Python is properly installed on your system

import sys
import platform

print("=" * 50)
print("Python Environment Check")
print("=" * 50)

# Check Python version
print(f"\nPython Version      : {sys.version.split()[0]}")
print(f"Python Installation  : {sys.prefix}")
print(f"Operating System    : {platform.system()} {platform.release()}")
print(f"Platform            : {platform.platform()}")

# Check if basic modules work
print("\n--- Checking Essential Modules ---")

modules_to_check = ["math", "os", "random", "datetime", "json"]
for module_name in modules_to_check:
    try:
        __import__(module_name)
        print(f"  [✓] {module_name} - Available")
    except ImportError:
        print(f"  [✗] {module_name} - Not Available")

# Print system architecture
print(f"\n--- System Info ---")
print(f"Processor           : {platform.processor()}")
print(f"Machine             : {platform.machine()}")
print(f"Python Architecture : {platform.architecture()[0]} bits")

# Success message
print("\n" + "=" * 50)
print("✓ Python is installed and working correctly!")
print("=" * 50)
print("\nYou are ready to start coding in Python for AI!")