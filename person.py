"""class person:
    def person_info(self,name,age):
        self.name = name
        self.age = age
        print("name = ",self.name)
        print("age = ",self.age)

class company:
    def company_info(self,company_name,location):
        print('inside company class')
        print("company name = ",company_name,"location = ",location)

class employee(person,company):
    def employee_info(self,salary,skills):
        print('inside employee class')
        print("salary = ",salary)
        print("skills = ",skills)

emp = employee()
emp.person_info("om",10)
emp.company_info("microsoft","ghansoli")
emp.employee_info(50000,["python","java"])
"""
"""""""""""
class Student:
    def __init__(self, name, marks , roll_no):
        self.name = name
        self.marks = marks
        self.roll_no = roll_no

    def display_info(self):
        print(f"Name: {self.name}, Marks: {self.marks}, Roll No: {self.roll_no}")

class StudenManagementSystem:
    def __init__(self):
        self.students = []

    def add_student(self,name,marks,roll_no):
        student = Student(name, marks, roll_no)
        self.students.append(student)
        return True

    def display_all_students(self):
        for student in self.students:
            student.display_info()

"""""
"""""""""
class Student:
    def __init__(self, name, marks , roll_no):
        self.name = name
        self.marks = marks
        self.roll_no = roll_no

    def display_info(self):
        print(f"Name: {self.name}, Marks: {self.marks}, Roll No: {self.roll_no}")
        print("-----------------------------")

class StudenManagementSystem:
    def __init__(self):
        self.students = []

    def add_student(self,name,marks,roll_no):
        student = Student(name, marks, roll_no)
        self.students.append(student)
        return True

    def display_all_students(self):
        for student in self.students:
            student.display_info()

def main():
    system = StudenManagementSystem()
    system.add_student("Krish", 85, 101)
    system.add_student("Om", 90, 102)
    system.add_student("Sarvesh", 90, 102)
    system.display_all_students()

if __name__ == "__main__":
    main()
"""""
class Student:
    def __init__(self, name, roll_no,marks):
        self.name=name
        self.roll_no=roll_no
        self.marks=marks
    
    def display(self):
        print("Name:",self.name)
        print("Roll number:", self.roll_no)
        print("Marks:", self.marks)
    
class StudentManagementSystem:
    def __init__(self):
        self.student_list=[]
        
    
    def add_student(self,name,roll_no,marks):
        student = Student(name,roll_no,marks)
        self.student_list.append(student)
        return True
        
    def display_student(self):
        
        for student in self.student_list:
            student.display()
    
    def find_student(self,roll_no):
        for student in self.student_list:
            if student.roll_no == roll_no:
                return student
            Student.display(student)
        return None
    
            
def main():
    system = StudentManagementSystem()
    system.add_student('Sarvesh',1,34)
    system.add_student('XQZ',2,44)
    system.add_student('Krish',3,50)
    c=int(input("Enter roll_no to check :"))
    system.find_student(c)
    system.display_student()