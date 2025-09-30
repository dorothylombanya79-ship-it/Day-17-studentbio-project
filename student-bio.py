

# Store 5 students in a list of dictionaries
students = [
    {"Name": "Alice", "Age": 20, "Major": "Computer Science"},
    {"Name": "Bob", "Age": 21, "Major": "Mechanical Engineering"},
    {"Name": "Charlie", "Age": 19, "Major": "Electrical Engineering"},
    {"Name": "David", "Age": 22, "Major": "Business Administration"},
    {"Name": "Eve", "Age": 20, "Major": "Biology"}
]

# Print all student bios neatly
print("=== Student Bios ===\n")
for s in students:
    print(f"Student Name: {s['Name']}")
    print(f"Age: {s['Age']}")
    print(f"Major: {s['Major']}\n")
