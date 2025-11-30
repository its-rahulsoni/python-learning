from pydantic import BaseModel, Field, EmailStr
from typing import Optional

class Student(BaseModel):
    name: str
    age: int
    grade: str
    email: str

class StudentRequest(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    age: int = Field(..., ge=5, le=100)   # ge = >=, le = <=
    email: EmailStr                      # auto email validation
    city: Optional[str] = Field(default=None, max_length=50)


#🔍 What each validation means:

# name: str = Field(..., min_length=2)
# → required field (... means mandatory), minimum 2 characters.

# age: int = Field(..., ge=5, le=100)
# → age must be between 5 and 100.

# email: EmailStr
# → automatically validates email format using regex.

# city: Optional[str]
# → optional field.

class StudentRequestForEx(BaseModel):
    name: str
    age: int
    email: EmailStr