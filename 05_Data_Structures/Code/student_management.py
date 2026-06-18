# student_management.py - Student Management System
# Uses lists, tuples, sets, and dictionaries together

print("=== Student Management System ===\n")

# Store all students in a dictionary
students = {}

def add_student(student_id, name, age, course, marks):
    """Add a new student to the system"""
    students[student_id] = {
        "name": name,
        "age": age,
        "course": course,
        "marks": marks,
        "grade": get_grade(marks)
    }
    print(f"   ✓ Student {name} added successfully!")

def get_grade(marks):
    """Calculate grade from marks"""
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    else:
        return "F"

def display_student(student_id):
    """Display details of a specific student"""
    if student_id in students:
        s = students[student_id]
        print(f"\n   Student ID: {student_id}")
        print(f"   Name:   {s['name']}")
        print(f"   Age:    {s['age']}")
        print(f"   Course: {s['course']}")
        print(f"   Marks:  {s['marks']}")
        print(f"   Grade:  {s['grade']}")
    else:
        print(f"   ✗ Student ID {student_id} not found!")

def display_all_students():
    """Display all students"""
    if not students:
        print("   No students in the system!")
        return
    print(f"\n   Total Students: {len(students)}")
    for student_id, info in students.items():
        print(f"   {student_id}: {info['name']} - {info['course']} - Grade: {info['grade']}")

def average_marks():
    """Calculate average marks of all students"""
    if not students:
        return 0
    total = sum(s["marks"] for s in students.values())
    return total / len(students)

def get_unique_courses():
    """Get list of unique courses using set"""
    return {s["course"] for s in students.values()}

def get_top_students(threshold=80):
    """Get students with marks above threshold"""
    top = [(s["name"], s["marks"]) for s in students.values() if s["marks"] >= threshold]
    return sorted(top, key=lambda x: x[1], reverse=True)

# Add some students
print("1. Adding students:")
add_student("S001", "Alice", 20, "Computer Science", 85)
add_student("S002", "Bob", 22, "Mathematics", 92)
add_student("S003", "Charlie", 19, "Physics", 78)
add_student("S004", "Diana", 21, "Computer Science", 95)
add_student("S005", "Eve", 20, "Mathematics", 72)

# Display all students
print("\n2. All students:")
display_all_students()

# Display specific student
print("\n3. Display specific student:")
display_student("S002")

# Statistics
print(f"\n4. Statistics:")
print(f"   Average marks: {average_marks():.2f}")
print(f"   Unique courses: {get_unique_courses()}")

# Top students
print("\n5. Top students (marks >= 80):")
top = get_top_students()
if top:
    for name, marks in top:
        print(f"   {name}: {marks}")
else:
    print("   No students found")

print("\n=== End of Student Management System ===")