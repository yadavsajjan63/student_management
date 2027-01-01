from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from func_test import ob_to_list, add_to_csv, get_all_students, get_stu_by_id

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
    
@app.get('/get_students')
def get_students():
    return {'all students': get_all_students()}

@app.get('/get_students/{i}')
def get_student_by_id(i: int):
    _ = get_stu_by_id(i)
    if _:
        return _
    raise HTTPException(
        status_code = 404,
        detail = 'student not found...'
    )