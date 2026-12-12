# student managme
from fastapi import FastAPI, Path, HTTPException, Query, Body
import json
from typing import Annotated, Optional
from pydantic import BaseModel, Field
app = FastAPI()


class student(BaseModel):
    id: Annotated[str, Field(
        description="student id of the student", examples=["S001"])]
    name: Annotated[str, Field(
        description="student name", examples=["Aarav Rahman"])]
    roll: Annotated[int, Field(gt=0, description="roll number", examples=[1])]
    age: Annotated[int, Field(gt=0, lt=51, examples=[20])]
    student_class: Annotated[int, Field(gt=0, lt=13, examples=[7])]
    math_marks: Annotated[int, Field(gt=0, lt=101, examples=[40])]
    english_marks: Annotated[int, Field(gt=0, lt=101, examples=[40])]
    science_marks: Annotated[int, Field(gt=0, lt=101, examples=[40])]
    phone: Annotated[str, Field(
        description="phone number", examples=["01245789632"])]


class student_update(BaseModel):

    name: Annotated[Optional[str], Field(default=None)]
    roll: Annotated[Optional[int], Field(default=None)]
    age: Annotated[Optional[int], Field(default=None)]
    student_class: Annotated[Optional[int], Field(default=None)]
    math_marks: Annotated[Optional[int], Field(default=None)]
    english_marks: Annotated[Optional[int], Field(default=None)]
    science_marks: Annotated[Optional[int], Field(default=None)]
    phone: Annotated[Optional[str], Field(default=None)]


def load_data():
    with open('student.json', 'r') as f:
        data = json.load(f)
    return data


def save_data(data):
    with open('student.json', 'w') as f:
        json.dump(data, f)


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
    valid_field = ["student_class", "age", "roll",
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
def create_student(student: student):
    data = load_data()
    if student.id in data:
        raise HTTPException(
            status_code=400, detail="student id already exists")
    student_id = student.id
    data[student_id] = student.model_dump()
    del data[student_id]["id"]
    save_data(data)
    return "successfully student created"


@app.put('/edit/{student_id}')
def edit_student(student_id: str, student: student_update):
    data = load_data()
    if student_id not in data:
        raise HTTPException(
            status_code=400, detail="student id not found")
    # student_id = student.id
    data[student_id].update(student.model_dump(exclude_unset=True))
    # del data[student_id]["id"]
    save_data(data)
    return "successfully student updated"

@app.delete('/delete/{student_id}')
def delete_student(student_id: str, student: student_update):
    data = load_data()
    if student_id not in data:
        raise HTTPException(
            status_code=400, detail="student id not found")
    # student_id = student.id
    del data[student_id]
    # del data[student_id]["id"]
    save_data(data)
    return "successfully student deleted"
