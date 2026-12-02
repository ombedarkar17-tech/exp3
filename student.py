class Employee:
    def __init__(self, emp_name, id_no, salary, department):
        self.name = emp_name
        self.id_no = id_no
        self.salary = salary
        self.department = department

    def display(self):
        print("Name:", self.name)
        print("ID Number:", self.id_no)
        print("Salary:", self.salary)
        print("Department:", self.department)
        print("-" * 20)



class employeeManagementSystem:
    def __init__(self):
        self.employeesList = []

    def add_employee(self, name, id_no, salary, department):
        employee = Employee(name, id_no, salary, department)
        self.employeesList.append(employee)
        return True

    def display_employees(self, department):
        if not self.employeesList:
            print("No employee records found.")
            return

        for employee in self.employeesList:
            if employee.department == department:
                employee.display()

    def find_employee(self, id_no,department):
        for employee in self.employeesList:
            if employee.id_no == id_no:
                employee.display()
                return
        print("Employee with ID number", id_no, "not found."
              "employee with department", department, "not found.")


def main():
    
    sms = employeeManagementSystem()

    while True:
        print("\n--- Employee Management System ---")
        print("1. Add Employee")
        print("2. Display All Employees under this department")
        print("3. Find Employee by ID Number and Department")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

 
        if choice == "1":
            name = input("Enter employee name: ")
            id_no = input("Enter ID number: ")
            salary = float(input("Enter salary: "))
            department = input("Enter department: ")
            sms.add_employee(name, id_no, salary, department)
            print("Employee added successfully!")

        elif choice == "2":
            print("\n--- Employee Records ---")
            department = input("Enter department to display: ")
            sms.display_employees(department)

        elif choice == "3":
            id_no = input("Enter ID number to search: ")
            department = input("Enter department to search: ")
            sms.find_employee(id_no, department)

        elif choice == "4":
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()