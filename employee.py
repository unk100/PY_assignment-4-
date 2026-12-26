employees = {}
for i in range(1, 4):
    name = (input(f"{i}. Enter employee name: "))
    salary = float(input(f"Enter the salary of {name}: "))
    employees[name] = salary

avg_salary = sum(employees.values())/len(employees)
print(f"The average salary of all the employee is: {avg_salary:.2f}")

for name, salary in employees.items():
    if salary > avg_salary:
        print("Salary more than average")
        print(f"{name}: {salary:.2f}")