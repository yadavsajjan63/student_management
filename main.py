from fastapi import FastAPI
from pydantic import BaseModel
from func_test import ob_to_list, add_to_csv

app = FastAPI()

class Student(BaseModel):
    stu_id: int
    name: str
    department: str
    course: str
    year: int
    div: str
    roll_no: int

@app.post("/add_student")
def add_student(s: Student):
    data = ob_to_list(s)
    add_to_csv(data)
    return {
        s.stu_id: s
    }

@app.get('/')
def home():
    return {'welcome': 'This is Student Management System.'}