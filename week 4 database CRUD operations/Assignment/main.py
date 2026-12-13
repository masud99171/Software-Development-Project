
from fastapi import FastAPI, Depends, HTTPException, status, Query
import modele
from typing import Annotated, Optional, Literal
from sqlalchemy.orm import Session

from database import engine, sessionlocal
from modele import moives
from pydantic import BaseModel, Field
# from router import auth

app = FastAPI()


class moive(BaseModel):
    id: int
    title: str
    director: str
    genre: Literal["action", "comedy", "drama", "thriller"]
    duration: int = Field(gt=0)
    rating: float = Field(ge=0, le=5)


class moive_update(BaseModel):
    title: Optional[str] = Field(default=None)
    director: Optional[str] = Field(default=None)
    genre: Optional[Literal["action", "comedy", "drama", "thriller"]] = Field(default=None)
    duration: Optional[int] = Field(default=None, gt=0)
    rating: Optional[float] = Field(default=None, ge=0, le=5)


modele.base.metadata.create_all(bind=engine)


def get_db():
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close()


db_dependency = Annotated[Session, Depends(get_db)]


@app.get('/movies')
def read_moive(db: db_dependency):
    return db.query(moives).all()



@app.get('/movies/sort')
def view_sorted_movies(
    db: db_dependency,
    sorted_by: str = Query('rating', description="sort on the basis of duration or rating"),
    order: str = Query('desc', description="choose order : asc or desc"),
):
    valid_field = ["duration", "rating"]
    valid_order = ['asc', 'desc']

    if order not in valid_order:
        raise HTTPException(
            status_code=400, detail=f'choose between {valid_order}'
        )
    if sorted_by not in valid_field:
        raise HTTPException(
            status_code=400, detail=f'invalid field , select from {valid_field}'
        )

    movies_list = db.query(moives).all()
    sort_order = True if order == 'desc' else False

    sorted_data = list(movies_list)
    sorted_data.sort(key=lambda x: getattr(x, sorted_by), reverse=sort_order)
    return sorted_data


@app.get('/movies/{movie_id}')
def a_moive(db: db_dependency, movie_id: int):
    movie_obj = db.query(moives).filter(moives.id == movie_id).first()
    if movie_obj is None:
        raise HTTPException(status_code=404, detail='movie not found')
    return movie_obj


@app.post('/create_movies', status_code=status.HTTP_201_CREATED)
def create_moive(db: db_dependency, new_moive: moive):
    existing = db.query(moives).filter(moives.id == new_moive.id).first()
    if existing:
        raise HTTPException(status_code=400, detail="Movie ID already exists")
    moive_model = moives(**new_moive.model_dump())
    db.add(moive_model)
    db.commit()
    db.refresh(moive_model)
    return moive_model


@app.put('/movies/{movie_id}')
def update_moive(db: db_dependency, movie_id: int, update_moive: moive_update):
    movie_obj = db.query(moives).filter(moives.id == movie_id).first()
    if movie_obj is None:
        raise HTTPException(status_code=404, detail='movie not found')

    update_data = update_moive.model_dump(exclude_unset=True)
    for key, val in update_data.items():
        setattr(movie_obj, key, val)

    db.commit()
    db.refresh(movie_obj)
    return movie_obj


@app.delete('/movies/{movie_id}')
def delete_moive(db: db_dependency, movie_id: int):
    movie_obj = db.query(moives).filter(moives.id == movie_id).first()
    if movie_obj is None:
        raise HTTPException(status_code=404, detail='movie not found')

    db.query(moives).filter(moives.id == movie_id).delete()
    db.commit()
    return {'message': 'delete kora hoye geche'}
