from app.models.student import Student

def process_student(student: Student) -> str:
    print("Received Student:", student)
    return f"Student {student.name} in grade {student.grade} processed successfully!"
