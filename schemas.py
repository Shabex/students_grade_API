# pydantic is the validation library
# BaseModel is the parent class for all our schemas (same idea as Base in SQLAlchemy database.py)
from pydantic import BaseModel

# Optional lets us mark fields as not required (we need this is for any UPDATE schema)
from typing import Optional

#StudentCreate - what the user sends to CREATE
# -is the schema for when someone wants to ADD an new student.
# (These are the fields they must sent in their request)
class StudentCreate(BaseModel):
    name: str
    course : str
    grade : float = 0.0
    email : str

# StudentUpdate - what the user sends to UPDATE
# Is the schema for when someone wants to change a student's detail.
# Optional because when updating a user should be able to send just one field and change only that
class StudentUpdate(BaseModel):
    name: Optional[str] = None  # Name is optional, if not sent, it is None (and we will skip updating it)
    course: Optional[str] = None
    grade: Optional[float] = None

# StudentResponse - What the API send back when a request is made
# id - after creating a student, we want to tell what id they were assigned to
class StudentResponse(BaseModel):
    id:int
    name : str
    course : str
    grade : float
    email : str

    class Config:   
        from_attributes = True 

# class Config:   # special inner class in pydantic (it holds a configuration settings)
# from_attributes = True - a bridge between the DB world and API world        
# without this line. Pydantic cannot read SQLAlchemy model objects
# this line will tell it, also accept SQLAlchemy objects 