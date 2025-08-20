emp_list= {'1001': {'name': 'Satya', 'age': 27, 'department': 'HR', 'salary': 50000},
           '1002': {'name': 'Kevin', 'age': 28, 'department': 'R&D', 'salary': 25000},
           '1003': {'name': 'Smith', 'age': 25, 'department': 'IT Dept', 'salary': 18000},
           '1004': {'name': 'jack', 'age': 23, 'department': 'Account Dept', 'salary': 15000}}


def main_menu():
    while True:
        print("\n===== Employee Management System =====")
        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search for Employee")
        print("4. Exit")
        
        choice = input("Enter your choice (1-4): ")
        
        if choice == '1':
            add_employee()
        elif choice == '2':
            view_employees()
        elif choice == '3':
            search_employee()
        elif choice == '4':
            print("Thank you for using the Employee Management System. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")


def add_employee():
    try:
        emp_id = int(input("Enter Employee ID: "))
        if emp_id in employees:
            print("Employee ID already exists. Please enter a unique ID.")
            return
        
        name = input("Enter Employee Name: ")
        age = int(input("Enter Employee Age: "))
        department = input("Enter Employee Department: ")
        salary = float(input("Enter Employee Salary: "))
        
        employees[emp_id] = {
            'name': name,
            'age': age,
            'department': department,
            'salary': salary
        }
        
        print(f"Employee {name} added successfully.")
    
    except ValueError:
        print("Invalid input. Please enter correct data types.")

def view_employees():
    if not employees:
        print("No employees available.")
        return
    
    print("\n{:<10} {:<15} {:<5} {:<15} {:<10}".format("Emp ID", "Name", "Age", "Department", "Salary"))
    print("-" * 60)
    for emp_id, details in employees.items():
        print("{:<10} {:<15} {:<5} {:<15} {:<10.2f}".format(
            emp_id, details['name'], details['age'], details['department'], details['salary']
        ))

def search_employee():
    try:
        emp_id = int(input("Enter Employee ID to search: "))
        if emp_id in employees:
            emp = employees[emp_id]
            print("\nEmployee Found:")
            print(f"Name      : {emp['name']}")
            print(f"Age       : {emp['age']}")
            print(f"Department: {emp['department']}")
            print(f"Salary    : {emp['salary']:.2f}")
        else:
            print("Employee not found.")
    except ValueError:
        print("Invalid input. Please enter a valid Employee ID.")

# Step 6 - Exit is handled in main_menu()

# Run the program
main_menu()

