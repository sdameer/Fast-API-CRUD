# this file is similar to the model.py file in django
from db import base
from sqlalchemy import Integer, Column, String


class Book(base):
    __tablename__ = "books"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String, index=True)
    author = Column(String, index=True)
    year = Column(Integer, index=True)
