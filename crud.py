# from sqlalchemy import create_engine
from sqlalchemy.orm import Session
import models, schemas

## CREATE Operation
def create_student(db:Session,student: schemas.StudentCreate):
    db_student = models.Student(**student.model_dump()) # Creates a student object which come as a dictionary, ** is used to unpack the dict
    db.add(db_student)  ## stage the record. Tell SQLAlchemy 'I want to save this'
    db.commit()         ## Is when the data is actually written to the db
    db.refresh(db_student)  ## It reload the object from DB after saving, (new id)
    return db_student  ## Returns the whole student object

## READ ONLY ONE RECORD
def get_student(db: Session, student_id:int):
    return db.query(models.Student).filter(models.Student.id == student_id).first()

## READ ALL RECORDS
def get_students(db: Session):
    return db.query(models.Student).all()


##  UPDATE a record
def update_student(db:Session, student_id:int, data: schemas.StudentUpdate):
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if not student:
        return None
    updates = data.model_dump(exclude_unset=True)
    for key, value in updates.items():
        setattr(student, key, value)

    db.commit()
    db.refresh(student)
    return student

## DELETE/REMOVE A RECORD
def delete_student(db:Session, student_id: int):
    ## Find the student first. We cannot delete something not found
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    ## if not found return None
    if not student:
        return None
    
    # Tells SQLAlchemy to delete this object
    db.delete(student)

    ## Save the deletion to disk
    db.commit()
    return student

