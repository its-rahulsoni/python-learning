class StudentAgeException(Exception):
    """
    Raised when student age is less than 18
    """
    def __init__(self, age: int, message: str = "Student must be at least 18 years old"):
        self.age = age
        self.message = message
        super().__init__(self.message)
