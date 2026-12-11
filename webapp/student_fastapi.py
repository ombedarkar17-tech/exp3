from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Student(BaseModel):
    roll_no: int
    name: str
    std: str
    marks: float
students = []

@app.post("/students/")
async def create_student(student: Student):
    for s in students:
        if s.roll_no == student.roll_no:
            return {"error": "Roll number already exists"}
    students.append(student)
    return {"roll_no": student.roll_no, "student": student}


@app.get("/students/")
async def read_all_students():
    return students

@app.get("/students/{roll_no}")
async def read_student(roll_no: int):
    for s in students:
        if s.roll_no == roll_no:
            return s
    return {"error": "Student not found"}

@app.put("/students/{roll_no}")
async def update_student(roll_no: int, student: Student):
    for i in range(len(students)):
        if students[i].roll_no == roll_no:
            students[i] = student
            return {"roll_no": roll_no, "student": student}
    return {"error": "Student not found"}

@app.delete("/students/{roll_no}")
async def delete_student(roll_no: int):
    for s in students:
        if s.roll_no == roll_no:
            students.remove(s)
            return {"message": "Student deleted"}
    return {"error": "Student not found"} 