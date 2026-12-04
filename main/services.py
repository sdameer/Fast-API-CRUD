from sqlalchemy.orm import Session # form db session to work with the database
from models import Book # the main model.py file
# in django we have in serializers to work with but here we have schemas.py file to work with the data and validate it
from schemas import BookCreate 

# here the BookCreate is the schema that we need 
# for Write or to create book for db 
# and even from validation
def create_book(db : Session , data : BookCreate):
    """    
        db : Session : the database session to work with the database  
        data : BookCreate : the data to create the book with
    """
    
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


def delete_book(db : Session , id : int):
    obj = get_book_by_id(db , id)
    if obj:
        db.delete(obj)
        db.commit()
    return obj
# here  synchronize_session=False is used to avoid the overhead of synchronizing 
# the session with the database after the delete operation. It can improve performance when you don't need to keep the session in sync with the database after the deletion.


def update_book(db : Session , id : int , data : BookCreate):
    obj = db.query(Book).filter(Book.id == id).first()
    if obj : 
        for key , value in data.model_dump().items():
            setattr(obj , key , value)
            # obj[key] = value
        db.commit()
        db.refresh(obj)
    # setattr() is a built-in Python function that allows you to set the value of an 
    # attribute of an object dynamically. In this case, it is used to update the attributes of the 
    # instance with the new values from the data object.
         