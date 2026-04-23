def check_result(mark):
    if mark >= 40:
        return 'Pass'
    else:
        return 'Fail'

students = []

while True:
    print(f"\n--- Student {len(students)+1} ---")
    name = input('Enter name: ')
    mark = int(input('Enter mark: '))
    result = check_result(mark)
    
    student = {"name": name, "mark": mark, "result": result}
    students.append(student)
    
    choice = input("Add another student? (y/n): ")
    if choice.lower() != 'y':
        break

print("\n=== All Student Results ===")
for s in students:
    print(f"Name: {s['name']}, Mark: {s['mark']}, Result: {s['result']}")