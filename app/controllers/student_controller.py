from fastapi import APIRouter, HTTPException
from app.models.student import Student, StudentRequest, StudentRequestForEx
from app.services.student_service import process_student, process_student_with_validation, create_student_service
from pydantic import BaseModel, Field, EmailStr

router = APIRouter()

# This is similar to Spring’s:
# @PostMapping("/student")
# public ResponseEntity<?> create(@RequestBody Student student)
@router.post("/student")
def create_student(student: Student):
    response = process_student(student)
    return {"message": response}


@router.post("/students")
def create_student(student: StudentRequest):
    return process_student_with_validation(student)


# ----------------------------------------------------------------------------------

# Global Exception Handling example ....
class StudentRequest(BaseModel):
    name: str
    age: int = Field(..., ge=18)
    email: EmailStr

class StudentResponse(BaseModel):
    name: str
    age: int
    message: str


@router.post("/create-student")
def create_student(student: StudentRequest):
    if student.age < 18:
        raise HTTPException(status_code=400, detail="Student must be at least 18")

    return {"message": "Student created successfully", "student": student}


# --------------------------------------------------------------

# Custom Exception Handling example ....
@router.post("/create")
def create_student(student: StudentRequestForEx):
    return create_student_service(student)