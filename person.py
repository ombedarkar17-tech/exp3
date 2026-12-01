class person:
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