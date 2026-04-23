def check_result(mark):
    if mark >= 40:
        return 'Pass'
    else:
        return 'Fail'

# List to store all students
students = []

# Ask how many students
count = int(input("How many students? "))

# Loop to input multiple students
for i in range(count):
    print(f"\n--- Student {i+1} ---")
    name = input('Enter name: ')
    mark = int(input('Enter mark: '))
    result = check_result(mark)
    
    # Store each student as a dictionary
    student = {
        "name": name,
        "mark": mark,
        "result": result
    }
    
    # Add to the list
    students.append(student)

# Print all students at the end
print("\n=== All Student Results ===")
print(f"{'Name':<15s} {'Mark':<6} {'Result':<6}")
print("-" * 30)

for s in students:
    print(f"{s['name']:<15} {s['mark']:<6} {s['result']:<6}")