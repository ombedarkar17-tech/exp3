class company:
    def get_company_name(self):
        print("In parent class company")
        return 'microsoft'

class Employee(company):
    def info(self):
        c_name = super().get_company_name()
        print("om work at", c_name)

emp = Employee()
emp.info()
emp.get_company_name()