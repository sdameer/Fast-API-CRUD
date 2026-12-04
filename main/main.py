from fastapi import FastAPI, Depends, HTTPException
from db import get_db, engine
import services
import models
import schemas
from sqlalchemy.orm import Session

app = FastAPI()


@app.get(
    "/books/",
    response_model=list[schemas.Book]
)
def get_all_books(
    db: Session = Depends(get_db)
):
    return services.get_books(db)



