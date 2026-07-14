from sqlalchemy.orm import Session
from app.models.student import Student
from app.schemas.student import StudentCreate

def get_students(db: Session):
    return db.query(Student).all()

def get_student_by_id(db: Session, student_id: int):
    return db.query(Student).filter(Student.id == student_id).first()

def create_student(db: Session, student_in: StudentCreate):
    db_student = Student(
        full_name=student_in.full_name,
        email=student_in.email,
        major=student_in.major,
        gpa=student_in.gpa
    )
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student

def update_student(db: Session, student_id: int, student_in: StudentCreate):
    db_student = get_student_by_id(db, student_id)
    if not db_student:
        return None
    db_student.full_name = student_in.full_name
    db_student.email = student_in.email
    db_student.major = student_in.major
    db_student.gpa = student_in.gpa
    db.commit()
    db.refresh(db_student)
    return db_student

def delete_student(db: Session, student_id: int):
    db_student = get_student_by_id(db, student_id)
    if not db_student:
        return None
    db.delete(db_student)
    db.commit()
    return db_student
