from fastapi import APIRouter
from app.models.request_models import UserCreateRequest
from app.models.response_models import UserResponse
from app.services.user_service import create_user_service

router = APIRouter()

@router.post("/users", response_model=UserResponse)
def create_user(req: UserCreateRequest):
    return create_user_service(req)
