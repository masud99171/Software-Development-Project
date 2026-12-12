from fastapi import FastAPI, APIRouter,Depends
from pydantic import BaseModel, Field
from model import users
from fastapi.responses import JSONResponse
from passlib.context import CryptContext
from typing import Annotated
from sqlalchemy.orm import Session
from database import  sessionlocal
router = APIRouter()

bcrypt_context = CryptContext(schemes=['bcrypt'],deprecated='auto')

class create_users(BaseModel):
    email: str
    username: str
    first_name: str
    last_name: str
    password: str
    role: str

def get_db():
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close()


db_dependency = Annotated[Session, Depends(get_db)]

@router.post('/createuser')
def create_users(db: db_dependency,new_user: create_users):
    user_model = users(
        email = new_user.email,
        username = new_user.username,
        first_name = new_user.first_name,
        last_name = new_user.last_name,
        hash_password = bcrypt_context.hash(new_user.password),
        role = new_user.role
    )
    # return user_model


    db.add(user_model)
    db.commit()
    return JSONResponse(status_code=201,content={'massage' : 'user created successfully'})
