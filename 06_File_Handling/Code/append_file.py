# append_file.py - Appending to Files in Python
# Adding content to existing files

print("=== Appending to Files ===\n")

# 1. Append a single line
print("1. Appending a single line:")
with open("06_File_Handling/Data/output.txt", "a") as file:
    file.write("This line was APPENDED to the file!\n")
print("    Line appended to 'output.txt'")

# 2. Append multiple lines
print("\n2. Appending multiple lines:")
new_fruits = ["Grape\n", "Orange\n", "Kiwi\n"]
with open("06_File_Handling/Data/fruits.txt", "a") as file:
    file.writelines(new_fruits)
print("    3 more fruits appended to 'fruits.txt'")

# 3. Append with a separator
print("\n3. Appending with a separator:")
with open("06_File_Handling/Data/output.txt", "a") as file:
    file.write("\n--- Append Log ---\n")
    file.write(f"Appended on: Python File Handling Demo\n")
    file.write("-" * 20 + "\n")
print("    Log entry appended with separator")

# 4. Read the file to see changes
print("\n4. Reading the appended file:")
with open("06_File_Handling/Data/fruits.txt", "r") as file:
    content = file.read()
print(f"   Updated fruits list:\n{content}")

# 5. Append with timestamp
print("\n5. Appending with timestamp:")
from datetime import datetime
with open("06_File_Handling/Data/output.txt", "a") as file:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    file.write(f"\n[Log Entry at {timestamp}]\n")
    file.write("File append operation completed successfully.\n")
print(f"    Log entry with timestamp '{timestamp}' appended")

print("\n=== End of Append File Tutorial ===")