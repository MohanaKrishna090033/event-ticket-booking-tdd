from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db import get_db
from app.repositories.users import UserRepository
from app.schemas import RegisterRequest, UserResponse
from app.services.auth import AuthService

router = APIRouter(prefix="/api/auth", tags=["auth"])


def get_auth_service(db: Session = Depends(get_db)) -> AuthService:
    return AuthService(UserRepository(db))


@router.post("/register", status_code=status.HTTP_201_CREATED, response_model=UserResponse)
def register(
    body: RegisterRequest, service: AuthService = Depends(get_auth_service)
) -> UserResponse:
    user = service.register(body.name, body.email, body.password)
    return UserResponse.model_validate(user)
