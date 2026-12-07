from pydantic import BaseModel , EmailStr , Field
class salary(BaseModel):
    title : str = Field(min_length=3, max_length=3, description="Currency must be a 3-letter code")
    salary : float = Field(gt=0, description="Salary must be greater than zero")
    contact_email : EmailStr

S = salary(title="USD", salary=5000.0, contact_email="om/2example.com")
print(S.salary)