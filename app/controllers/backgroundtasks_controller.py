from fastapi import APIRouter, BackgroundTasks

router = APIRouter(prefix="/background", tags=["Users"])

def send_email(to: str, message: str):
    # Fake email logic
    print(f"Sending email to {to}: {message}")

@router.post("/register")
def register_user(email: str, background_tasks: BackgroundTasks):
    # Schedule background task
    background_tasks.add_task(send_email, email, "Welcome to our platform!")

    return {"message": "User registered successfully!"}
