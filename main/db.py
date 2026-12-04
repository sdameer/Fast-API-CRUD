import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./test.db")

engine = create_engine(url=DATABASE_URL)

local_session = sessionmaker(
    autocommit= False , # avoid the automatic commit of changes to the database after each query
    autoflush = False , # avoid the automatic flush of changes to the database before a query is executed
    bind = engine  
)

# this will help us to create tables 
base = declarative_base()

def get_db():
    """
        Generator ,  that yields a database session object.
    """    
    db = local_session()
    try : 
        yield db
    finally : 
        db.close()
    
    
def create_table():
    """
        Create tables in the database 
    """
    base.metadata.create_all(bind=engine)
    
