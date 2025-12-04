from fastapi import APIRouter
from app.oops.oops_demo import Student, StudentRecord

router = APIRouter(prefix="/oop-demo", tags=["OOP Demo"])


@router.get("/student")
def get_student_demo():
    # Create an object of Student (OOP in action)
    student = Student(
        name="Rahul",
        age=22,
        email="rahul@example.com",
        grade="A"
    )

    # Use methods from Person + Student classes
    intro = student.introduce()
    details = student.get_details()

    # Use dataclass
    record = StudentRecord(name="Rahul", grade="A", score=95)

    return {
        "introduction": intro,
        "student_details": details,
        "record": record.__dict__  # convert dataclass to dict
    }
