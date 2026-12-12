# student managme
from fastapi import FastAPI, Path, HTTPException, Query,Body

import json

app = FastAPI()


def load_data():
    with open('student.json', 'r') as f:
        data = json.load(f)
    return data
def save_data(data):
    with open('student.json', 'w') as f:
     json.dump(data,f)   


@app.get("/")
def hello():
    return "student Management system api"


@app.get("/about")
def about():
    return "a fully functional api to manage our student records"


@app.get("/view")
def view_students():
    data = load_data()
    return data


@app.get("/view/{student_id}")
def view_student(student_id: str = Path(..., description="student id of the student", example="S001")):
    data = load_data()
    if student_id in data:
        return data[student_id]
    else:
        raise HTTPException(status_code=404, detail='student not found')


@app.get("/sort")
def view_sorted_student(sorted_by: str = Query(..., description="sort on the besis of class,age"), order: str = Query('asc', description="choose order : asc or desc")):
    valid_field = ["class", "age", "roll",
                   "math_marks", "english_marks", "science_marks"]

    valid_order = ['asc', 'desc']
    if order not in valid_order:
        raise HTTPException(
            status_code=404, detail=f'choose between {valid_field}')
    if sorted_by not in valid_field:
        raise HTTPException(
            status_code=404, detail=f'invalid field , select from {valid_field}')
    data = load_data()

    sort_order = True if order == 'asc' else False
    sorted_data = list(data.values())
    sorted_data.sort(key=lambda x: x[sorted_by], reverse=sort_order)
    return sorted_data


@app.post('/create')
def create_student(student : dict = Body()):
    data = load_data()
    student_id = student["id"]
    data[student_id] = student
    del data[student_id]["id"]
    save_data(data)
    return "successfully student created"
