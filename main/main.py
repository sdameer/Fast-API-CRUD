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
        raise HTTPException(status_code=404, detail=f"Not found")
    return obj


@app.post("/books/", response_model=schemas.Book)
def create_book(data: schemas.BookCreate, db: Session = Depends(get_db)):
    return services.create_book(db, data)


@app.put("/books/{id}", response_model=schemas.Book)
def update_book(id: int, data: schemas.BookCreate, db: Session = Depends(get_db)):
    obj = services.get_book_by_id(db, id)    
    if not obj:
        raise HTTPException(status_code=404, detail=f"Not found")
    services.update_book(db, id, data)    
    return obj


@app.delete("/books/{id}", response_model=schemas.Book)
def delete_book(id : int ,db : Session = Depends(get_db)):
    obj = services.get_book_by_id(db, id)
    if not obj:
        raise HTTPException(status_code=404, detail=f"Not found")
    services.delete_book(db, id)
    return obj