import json
from fastapi import FastAPI, Path, HTTPException, Body, Query

app = FastAPI(title='Book library API')


def load_data():
    with open('books.json', 'r') as f:
        data = json.load(f)
    return data


def save_data(data):
    with open('books.json', 'w') as f:
        json.dump(data, f)


@app.get("/")
def hello():
    return "book list is here"


@app.get("/books")
def all_books():
    books = load_data()
    return books


@app.get("/view/{book_id}")
def view_by_id(book_id: str = Path(..., description="book id", example="1")):
    data = load_data()

    if book_id in data:
        return data[book_id]
    else:
        HTTPException(status_code=404, detail='id thik kore dao')


@app.post("/create")
def create_book(book: dict = Body()):
    data = load_data()

    if book["id"] in data:
        return "alrady exist"
    book_id = book["id"]
    data[book_id] = book
    del data[book_id]["id"]
    save_data(data)
    return "successfully book created"


@app.get("/sort")
def view_sorted_student(sorted_by: str = Query(..., description="sort on the besis of class,age"), order: str = Query('asc', description="choose order : asc or desc")):
    valid_field = ["pages", "rating"]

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
