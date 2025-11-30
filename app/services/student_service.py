from app.models.student import Student, StudentRequestForEx
from app.exceptions.student_exceptions import StudentAgeException

def process_student(student: Student) -> str:
    print("Received Student:", student)
    return f"Student {student.name} in grade {student.grade} processed successfully!"

def process_student_with_validation(student):
    # for now just printing & returning a response
    print("Service received:", student)

    return {
        "message": "Student created successfully",
        "data": student
    }



# Custom Exception handling case ....
def create_student_service(student: StudentRequestForEx):
    if student.age < 18:
        raise StudentAgeException(student.age)
    
    # Normally you would save to DB here
    return {
        "message": "Student created successfully",
        "student": student
    }