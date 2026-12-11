from sqlalchemy import Column, Integer, String, Float, Date
from database import Base

class Employee(Base):
    __tablename__ = "employees"

    emp_id        = Column("EmployeeID", Integer, primary_key=True, autoincrement=True)
    firstname     = Column("FirstName", String(50), nullable=False)
    lastname      = Column("LastName", String(50), nullable=False)
    email         = Column("Email", String(100), unique=True)
    salary        = Column("Salary", Float)
    hire_date     = Column("HireDate", Date)
    gender        = Column("Gender", String(10))
    department_id = Column("DepartmentID", Integer)
    # If departments has a DepartmentID primary key, use:
    # department_id = Column("DepartmentID", Integer, ForeignKey("departments.DepartmentID"))