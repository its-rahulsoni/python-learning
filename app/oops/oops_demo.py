from dataclasses import dataclass

# -------------------------------------------
# 1️⃣ MIXIN CLASS — adds extra reusable behaviour
# -------------------------------------------

class EmailMixin:
    def send_email(self, message: str):
        print(f"Sending email to {self.email}: {message}")


# -------------------------------------------
# 2️⃣ BASE CLASS — Parent class
# -------------------------------------------

class Person:
    # Constructor
    def __init__(self, name: str, age: int):
        self.name = name      # Instance variable
        self.age = age        # Instance variable

    def introduce(self):
        return f"Hi, I'm {self.name} and I'm {self.age} years old."


# -------------------------------------------
# 3️⃣ CHILD CLASS — Inherits Person + Mixin
# -------------------------------------------

class Student(Person, EmailMixin):
    def __init__(self, name: str, age: int, email: str, grade: str):
        # Call parent constructor
        super().__init__(name, age)

        self.email = email
        self.grade = grade

    def get_details(self):
        return {
            "name": self.name,
            "age": self.age,
            "grade": self.grade,
            "email": self.email
        }


# -------------------------------------------
# 4️⃣ DATA CLASS — Best for storing pure data
# -------------------------------------------

@dataclass
class StudentRecord:
    name: str
    grade: str
    score: int
