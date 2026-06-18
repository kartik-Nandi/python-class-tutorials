# read_file.py - Reading Files in Python
# Different ways to read text files

print("=== Reading Files ===\n")

# 1. Read entire file at once
print("1. Reading entire file:")
file_path = "06_File_Handling/Data/sample.txt"
with open(file_path, "r") as file:
    content = file.read()
print(content)

# 2. Read line by line
print("2. Reading line by line:")
with open(file_path, "r") as file:
    for line in file:
        print(f"   Line: {line.strip()}")

# 3. Read all lines into a list
print("\n3. Reading all lines into a list:")
with open(file_path, "r") as file:
    lines = file.readlines()
print(f"   Total lines: {len(lines)}")
print(f"   First line: {lines[0].strip()}")
print(f"   Last line:  {lines[-1].strip()}")

# 4. Using readline() method
print("\n4. Using readline() method:")
with open(file_path, "r") as file:
    first_line = file.readline()
    second_line = file.readline()
print(f"   1st line: {first_line.strip()}")
print(f"   2nd line: {second_line.strip()}")

# 5. Check if file exists before reading
print("\n5. Safe file reading with error handling:")
import os
file_to_check = "06_File_Handling/Data/sample.txt"
if os.path.exists(file_to_check):
    with open(file_to_check, "r") as file:
        print(f"   File found! Contents preview:")
        preview = file.read()[:50]
        print(f"   {preview}...")
else:
    print(f"   File not found: {file_to_check}")

print("\n=== End of Read File Tutorial ===")