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
        self.emp_List = []

    def add_employee(self, name, id_no, salary, department):
        employee = Employee(name, id_no, salary, department)
        self.emp_List.append(employee)
        return True

    def display_employees(self):
        if not self.emp_List:
            print("No employee records found.")
            return

        for employee in self.emp_List:
            employee.display()

    def find_employee(self, id_no):
        for employee in self.emp_List:
            if employee.id_no == id_no:
                employee.display()
                return
        print("Employee with ID number", id_no, "not found.")


def main():
    
    sms = employeeManagementSystem()

    while True:
        print("\n--- Employee Management System ---")
        print("1. Add Employee")
        print("2. Display All Employees")
        print("3. Find Employee by ID Number")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

 
        if choice == "1":
            name = input("Enter student name: ")
            roll_no = input("Enter roll number: ")
            marks = float(input("Enter marks: "))
            sms.add_student(name, roll_no, marks)
            print("Student added successfully!")

        elif choice == "2":
            print("\n--- Student Records ---")
            sms.display_students()

        elif choice == "3":
            roll_no = input("Enter roll number to search: ")
            sms.find_student(roll_no)

        elif choice == "4":
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()