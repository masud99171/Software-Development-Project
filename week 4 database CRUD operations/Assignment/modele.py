from database import base
from sqlalchemy import Column,Integer,String,Float


class moives(base):
    __tablename__='moives'
    id = Column(Integer,primary_key=True)
    title = Column(String)
    director = Column(String)
    genre = Column(String)
    duration = Column(Integer)
    rating = Column(Float)