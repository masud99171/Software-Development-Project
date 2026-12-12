from fastapi import FastAPI, Depends,HTTPException, status
import model
from typing import Annotated
from sqlalchemy.orm import Session
from database import engine, sessionlocal
from model import todos
from pydantic import BaseModel, Field
from typing import Optional
from router import auth

app = FastAPI()

class todo(BaseModel):
         id :int
         title :str
         description :str = Field(max_length=100)
         priority : int = Field(gt=0,lt = 6)
         completed : bool

class todo_update(BaseModel):
         title :Optional[str] = Field(default=None)
         description :Optional[str] = Field(default=None,max_length=100)
         priority : Optional[int] = Field(default=None,gt=0,lt = 6)
         completed : Optional[bool] =Field(default=None)

model.base.metadata.create_all(bind=engine)
app.include_router(auth.router)


def get_db():
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close()


db_dependency = Annotated[Session, Depends(get_db)]


@app.get('/')
def read_todos(db: db_dependency):
    return db.query(todos).all()


@app.get('/todo/{todo_id}')
def a_todo(db : db_dependency,todo_id:int):
    todo= db.query(todos).filter(todos.id == todo_id).first()
    if todo is not None:
        return todo
    else:
        raise HTTPException(status_code = 404 , detail='to do not found')


@app.post('/create')
def create_todos(db: db_dependency , new_todo : todo):
    todo_model = todos(**new_todo.model_dump())
    db.add(todo_model)
    db.commit()

@app.put('/edit/{todo_id}')
def update_todo(db : db_dependency,todo_id:int,update_todo: todo_update):
    todo= db.query(todos).filter(todos.id == todo_id).first()
    if todo is  None:
        raise HTTPException(status_code = 404 , detail='to do not found')

    update_data = update_todo.model_dump(exclude_unset=True) # sudhu oi val ke niye kaj kore jeta input e ache ,, jeta nai oita niye somossa kore na

    for key , val in update_data.items():
         setattr(todo,key,val)
    db.commit()
    return 'kaj hoyeche'


@app.delete('/delete/{todo_id}')
def delete_todo(db : db_dependency,todo_id:int):
    todo= db.query(todos).filter(todos.id == todo_id).first()
    if todo is  None:
        raise HTTPException(status_code = 404 , detail='to do not found')

    db.query(todos).filter(todos.id == todo_id).delete()
    db.commit()
    return 'delete kora hoye geche'

