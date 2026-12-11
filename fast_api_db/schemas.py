from pydantic import BaseModel 

class EmployeeCreate(BaseModel):
    firstname: str
    email: str
    salary: float

class EmployeeResponse(EmployeeCreate):
    emp_id: int
    #model_config = ConfigDict(from_attributes=True)
    class Config:
        from_attributes = True