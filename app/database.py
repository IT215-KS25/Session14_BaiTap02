import pymysql
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Ensure the database exists before establishing SQLAlchemy connection
def create_database_if_not_exists():
    connection = pymysql.connect(
        host="localhost",
        user="root",
        password="123456"
    )
    try:
        with connection.cursor() as cursor:
            cursor.execute("CREATE DATABASE IF NOT EXISTS student_db")
        connection.commit()
    finally:
        connection.close()

create_database_if_not_exists()

SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:123456@localhost:3306/student_db"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
