from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class Student(BaseModel):
    id: int
    name: str
    age: int
    department: str


students = [
    {
        "id": 1,
        "name": "Ali",
        "age": 20,
        "department": "Computer Science"
    },
    {
        "id": 2,
        "name": "Sara",
        "age": 21,
        "department": "Software Engineering"
    }
]


@app.get("/")
def home():
    return {"message": "Welcome to Student Management API"}


@app.get("/students")
def get_students():
    return students


@app.get("/students/{id}")
def get_student(id: int):
    for student in students:
        if student["id"] == id:
            return student
    raise HTTPException(status_code=404, detail="Student not found")


@app.post("/students", status_code=201)
def add_student(student: Student):
    students.append(student.model_dump())
    return {
        "message": "Student added successfully",
        "student": student
    }


@app.put("/students/{id}")
def update_student(id: int, updated_student: Student):
    for index, student in enumerate(students):
        if student["id"] == id:
            students[index] = updated_student.model_dump()
            return {
                "message": "Student updated successfully",
                "student": updated_student
            }
    raise HTTPException(status_code=404, detail="Student not found")


@app.delete("/students/{id}")
def delete_student(id: int):
    for student in students:
        if student["id"] == id:
            students.remove(student)
            return {"message": "Student deleted successfully"}
    raise HTTPException(status_code=404, detail="Student not found")