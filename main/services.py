from sqlalchemy.orm import Session # form db session to work with the database
from models import Book # the main model.py file
# in django we have in serializers to work with but here we have schemas.py file to work with the data and validate it
from schemas import BookCreate 

# here the BookCreate is the schema that we need 
# for Write or to create book for db 
# and even from validation
def create_book(db : Session , data : BookCreate):
    # model_dump()  used to convert data to json
    book_instance = Book(**data.model_dump())
    db.add(book_instance)
    db.commit()
    db.refresh(book_instance)
    return book_instance 


    
def get_books(db:Session):
    return db.query(Book).all()

def get_book_by_id(db:Session, id : int):
    return db.query(Book).filter(Book.id == id).first()
