employees = [
    {"name": "krishna", "department": "IT", "salary": 60000},
    {"name": "akhil", "department": "HR", "salary": 50000},
    {"name": "maya", "department": "IT", "salary": 70000},
]

# Function 1: Get average salary by department
def get_average_salary(dept):
    total = 0
    count = 0
    
    for employee in employees:
        if employee["department"] == dept:
            total = total + employee["salary"]
            count = count + 1
    
    average = total / count
    return average

# Function 2: Find highest paid employee
def find_highest_paid():
    highest = employees[0]
    
    for employee in employees:
        if employee["salary"] > highest["salary"]:
            highest = employee
    
    return highest

# Function 3: Give 10% raise to department
def give_raise(dept):
    for employee in employees:
        if employee["department"] == dept:
            employee["salary"] = employee["salary"] * 1.10

# Show all employees
print("All Employees:")
for emp in employees:
    print(f"{emp['name']} works in {emp['department']} and earns ${emp['salary']}")

# Test function 1
print(f"\nAverage IT salary: ${get_average_salary('IT')}")
print(f"Average HR salary: ${get_average_salary('HR')}")

# Test function 2  
top_employee = find_highest_paid()
print(f"\nHighest paid: {top_employee['name']} earns ${top_employee['salary']}")

# Test function 3
print("\nGiving IT department 10% raise...")
print(give_raise("IT"))

print("\nAfter raise:")
for emp in employees:
    print(f"{emp['name']} works in {emp['department']} and earns ${emp['salary']}")