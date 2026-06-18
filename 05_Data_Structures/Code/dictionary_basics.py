# dictionary_basics.py - Understanding Python Dictionaries
# Dictionaries store key-value pairs

print("=== Dictionary Basics ===\n")

# 1. Creating dictionaries
print("1. Creating dictionaries:")
student = {
    "name": "Alice",
    "age": 20,
    "course": "Computer Science",
    "grade": "A"
}
numbers = {1: "one", 2: "two", 3: "three"}

print(f"   student:     {student}")
print(f"   numbers:     {numbers}")

# 2. Accessing values
print("\n2. Accessing values:")
print(f"   student['name']:   {student['name']}")
print(f"   student['grade']:  {student['grade']}")
print(f"   student.get('age'): {student.get('age')}")

# 3. Modifying dictionaries
print("\n3. Modifying dictionaries:")
student["age"] = 21
print(f"   After age change: {student['age']}")

student["city"] = "New York"  # Add new key-value
print(f"   After adding city: {student}")

del student["grade"]
print(f"   After deleting grade: {student}")

# 4. Dictionary methods
print("\n4. Dictionary methods:")
print(f"   Keys:   {list(student.keys())}")
print(f"   Values: {list(student.values())}")
print(f"   Items:  {list(student.items())}")

# 5. Looping through dictionaries
print("\n5. Looping through dictionaries:")
for key, value in student.items():
    print(f"     {key}: {value}")

# 6. Checking if key exists
print("\n6. Checking if key exists:")
print(f"   'name' in student: {'name' in student}")

# 7. Nested dictionaries
print("\n7. Nested dictionaries:")
classroom = {
    "student1": {"name": "Alice", "age": 20, "marks": 85},
    "student2": {"name": "Bob", "age": 22, "marks": 92},
}
for student_id, info in classroom.items():
    print(f"   {student_id}: {info['name']} - {info['marks']} marks")

# 8. Practical example - Word counter
print("\n8. Word frequency counter:")
sentence = "the quick brown fox jumps over the lazy dog"
word_count = {}
for word in sentence.split():
    word_count[word] = word_count.get(word, 0) + 1
print(f"   '{sentence}'")
print(f"   Word counts: {word_count}")

print("\n=== End of Dictionary Basics Tutorial ===")