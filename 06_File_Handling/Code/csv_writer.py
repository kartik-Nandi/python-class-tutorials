# csv_writer.py - Writing CSV Files in Python
# Creating and writing CSV (Comma Separated Values) files

print("=== CSV Writer ===\n")

# 1. Write a new CSV file
print("1. Creating a new CSV file:")
new_students = [
    ["ID", "Name", "Age", "Course", "Marks"],
    ["S101", "John", "20", "Data Science", "88"],
    ["S102", "Jane", "21", "AI", "94"],
    ["S103", "Mike", "19", "Cybersecurity", "76"],
]

with open("06_File_Handling/Data/new_students.csv", "w") as file:
    for row in new_students:
        line = ",".join(row) + "\n"
        file.write(line)
print("   ✓ 'new_students.csv' created successfully!")

# 2. Read the newly created CSV
print("\n2. Reading the new CSV file:")
with open("06_File_Handling/Data/new_students.csv", "r") as file:
    for line in file:
        print(f"   {line.strip()}")

# 3. Append to existing CSV
print("\n3. Appending to existing CSV:")
with open("06_File_Handling/Data/new_students.csv", "a") as file:
    file.write("S104,Sarah,22,Data Science,91\n")
    file.write("S105,Tom,20,AI,85\n")
print("   ✓ 2 more students appended!")

# 4. Create a CSV with formatted data
print("\n4. Creating product inventory CSV:")
products = [
    ["Product", "Price", "Quantity", "Total"],
    ["Laptop", "999.99", "5", "4999.95"],
    ["Mouse", "25.50", "20", "510.00"],
    ["Keyboard", "75.00", "15", "1125.00"],
    ["Monitor", "299.99", "8", "2399.92"],
]

with open("06_File_Handling/Data/products.csv", "w") as file:
    for row in products:
        file.write(",".join(row) + "\n")
print("   ✓ 'products.csv' created with inventory data!")

# 5. Read back products and calculate total
print("\n5. Processing product data:")
total_inventory_value = 0
with open("06_File_Handling/Data/products.csv", "r") as file:
    next(file)  # Skip header
    for line in file:
        data = line.strip().split(",")
        price = float(data[1])
        quantity = int(data[2])
        item_total = float(data[3])
        total_inventory_value += item_total
        print(f"   {data[0]:10s} x {quantity:2d} = ${item_total:.2f}")
    
print(f"\n   Total inventory value: ${total_inventory_value:.2f}")

print("\n=== End of CSV Writer Tutorial ===")