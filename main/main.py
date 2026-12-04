from fastapi import FastAPI, Depends, HTTPException
from db import get_db, engine
import services
import models
import schemas
from sqlalchemy.orm import Session


app = FastAPI()


@app.get("/books/", response_model=list[schemas.Book])
def get_all_books(db: Session = Depends(get_db)):
    return services.get_books(db)


@app.get("/books/{id}", response_model=schemas.Book)
def get_book_by_id(id: int, db: Session = Depends(get_db)):
    obj = services.get_book_by_id(db, id)
    if not obj:
        raise HTTPException(status_code=404, detail=f"{id} not found")
    return obj

