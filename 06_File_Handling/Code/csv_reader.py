# csv_reader.py - Reading CSV Files in Python
# CSV (Comma Separated Values) file handling

print("=== CSV Reader ===\n")

# 1. Basic CSV reading
print("1. Reading CSV file line by line:")
with open("06_File_Handling/Data/students.csv", "r") as file:
    for line in file:
        print(f"   {line.strip()}")

# 2. Parse CSV manually (split by comma)
print("\n2. Parsing CSV data:")
with open("06_File_Handling/Data/students.csv", "r") as file:
    header = file.readline().strip().split(",")
    print(f"   Headers: {header}")
    
    print("\n   Student Data:")
    for line in file:
        data = line.strip().split(",")
        print(f"   ID: {data[0]}, Name: {data[1]}, Age: {data[2]}, Course: {data[3]}, Marks: {data[4]}")

# 3. Calculate average marks from CSV
print("\n3. Calculating average marks:")
total_marks = 0
student_count = 0
with open("06_File_Handling/Data/students.csv", "r") as file:
    next(file)  # Skip header
    for line in file:
        data = line.strip().split(",")
        marks = int(data[4])
        total_marks += marks
        student_count += 1

average = total_marks / student_count if student_count > 0 else 0
print(f"   Total students: {student_count}")
print(f"   Total marks: {total_marks}")
print(f"   Average marks: {average:.2f}")

# 4. Filter students by course
print("\n4. Filtering by course (Computer Science):")
with open("06_File_Handling/Data/students.csv", "r") as file:
    next(file)  # Skip header
    print("   CS Students:")
    for line in file:
        data = line.strip().split(",")
        if data[3] == "Computer Science":
            print(f"   - {data[1]} (Marks: {data[4]})")

# 5. Find top performer
print("\n5. Finding top performer:")
top_student = None
top_marks = 0
with open("06_File_Handling/Data/students.csv", "r") as file:
    next(file)
    for line in file:
        data = line.strip().split(",")
        marks = int(data[4])
        if marks > top_marks:
            top_marks = marks
            top_student = data[1]

print(f"   Top Student: {top_student} with {top_marks} marks")

print("\n=== End of CSV Reader Tutorial ===")