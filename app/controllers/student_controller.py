from fastapi import APIRouter
from app.models.student import Student
from app.services.student_service import process_student

router = APIRouter()

# This is similar to Spring’s:
# @PostMapping("/student")
# public ResponseEntity<?> create(@RequestBody Student student)
@router.post("/student")
def create_student(student: Student):
    response = process_student(student)
    return {"message": response}
