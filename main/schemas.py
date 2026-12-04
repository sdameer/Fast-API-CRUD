# this file is similar to the serializers.py file in django rest framework. 


from pydantic import BaseModel 
from pydantic import ConfigDict


class BookBase(BaseModel):
    title : str
    description : str
    author : str
    year : int
    
    
class BookCreate(BookBase):
    pass

class Book(BaseModel):
    id : int
    title : str
    description : str
    author : str
    year : int
    
    
    model_config = ConfigDict(from_attributes=True)
    # tells Pydantic 
    # Don't expect a dictionary
    # Read the values directly from the object's attributes
        
        
        