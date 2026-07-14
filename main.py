from fastapi import FastAPI
from app.database import engine, Base
from app.routers.student import router as student_router

# Create tables in the MySQL database if they do not exist
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student Management API")

# Include the student router with the /students prefix
app.include_router(student_router, prefix="/students", tags=["Students"])

@app.get("/")
def root():
    return {"message": "Welcome to the Student Management API"}
