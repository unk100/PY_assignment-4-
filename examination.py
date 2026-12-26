students = {}
num_students = 10
num_subjects = 5

for i in range(num_students):
    name = input(f"\nEnter name of student {i + 1}: ")
    marks = []
    for j in range(num_subjects):
        mark = float(input(f"  Enter marks for subject {j + 1} (out of 100): "))
        marks.append(mark)
    students[name] = marks

passed_students = []
failed_count = 0
highest_percentage = -1
top_student = ""

print("\nStudent Results")
for name, marks in students.items():
    total = sum(marks)
    percentage = (total / (num_subjects * 100)) * 100
    print(f"{name}: Total = {total}, Percentage = {percentage:.2f}%")

    if min(marks) >= 35:
        passed_students.append(name)
    else:
        failed_count += 1

    if percentage > highest_percentage:
        highest_percentage = percentage
        top_student = name

print("Students who passed all subjects:", passed_students)
print(f"Student with highest percentage: {top_student} ({highest_percentage:.2f}%)")
print("Total number of students who failed:", failed_count)