from pydantic import BaseModel , EmailStr , Field
class product(BaseModel):
    title : str = Field(min_length=3, max_length=50)
    price : float = Field(gt=0,it = 100,description="Price must be greater than zero")
    contact_email : EmailStr

item = product(title="Laptop", price=99.0, contact_email="om@example.com")
print(item.title)


class salary(BaseModel):
    title : str = Field(min_length=3, max_length=3, description="Currency must be a 3-letter code")
    salary : float = Field(gt=0, description="Salary must be greater than zero")
    contact_email : EmailStr

S = salary(title="USD", salary=5000.0, contact_email="om/2example.com")
print(S.salary)