# write_file.py - Writing Files in Python
# Creating and writing to text files

print("=== Writing Files ===\n")

# 1. Write to a new file (overwrites if exists)
print("1. Writing to a new file:")
with open("06_File_Handling/Data/output.txt", "w") as file:
    file.write("Hello, this is a new file!\n")
    file.write("This line was written using Python.\n")
    file.write("File handling is easy!\n")
print("   ✓ File 'output.txt' created and written successfully!")

# 2. Writing multiple lines at once
print("\n2. Writing multiple lines using writelines():")
lines = [
    "Apple\n",
    "Banana\n",
    "Cherry\n",
    "Mango\n"
]
with open("06_File_Handling/Data/fruits.txt", "w") as file:
    file.writelines(lines)
print("   ✓ File 'fruits.txt' created with 4 fruits!")

# 3. Writing numbers to a file
print("\n3. Writing numbers to a file:")
with open("06_File_Handling/Data/numbers.txt", "w") as file:
    for i in range(1, 11):
        file.write(f"{i}\n")
print("   ✓ Numbers 1 to 10 written to 'numbers.txt'")

# 4. Writing with formatting
print("\n4. Writing formatted data:")
with open("06_File_Handling/Data/students_output.txt", "w") as file:
    file.write("Student Records\n")
    file.write("=" * 30 + "\n")
    file.write(f"{'Name':10s} {'Age':5s} {'Grade':5s}\n")
    file.write("-" * 20 + "\n")
    file.write(f"{'Alice':10s} {'20':5s} {'A':5s}\n")
    file.write(f"{'Bob':10s} {'22':5s} {'A+':5s}\n")
    file.write(f"{'Charlie':10s} {'19':5s} {'B':5s}\n")
print("   ✓ Formatted file 'students_output.txt' created!")

# 5. Verify files were created
print("\n5. Verifying created files:")
import os
files_to_check = ["output.txt", "fruits.txt", "numbers.txt", "students_output.txt"]
for f in files_to_check:
    path = f"06_File_Handling/Data/{f}"
    if os.path.exists(path):
        size = os.path.getsize(path)
        print(f"   ✓ {f} ({size} bytes)")
    else:
        print(f"   ✗ {f} not found")

print("\n=== End of Write File Tutorial ===")