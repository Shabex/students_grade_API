# Column - How we define a column in our table
# Integer, String, Float - Data Types for each column
from sqlalchemy import Column, Integer, String, Float
# we import the base from our own file database.py
# Base - parent class from which our students class will inherit fromm
from database import Base

class Student(Base):        ## Python class called student
    __tablename__ = "students"   #sets the actual name of the table inside the database

    id = Column(Integer, primary_key=True, index=True) # unique identifier
    name = Column(String, nullable=False) # String is a text, nullable=False - means the field is required
    course = Column(String, nullable=False)
    grade = Column(Float, default=0.0) # if no grade given it will default to 0.0
    email = Column(String, unique=True) #unique = True - means no two students share the same email addressclea