from datetime import timedelta

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.clock import SystemClock
from app.config import get_settings
from app.db import get_db
from app.repositories.users import UserRepository
from app.schemas import LoginRequest, RegisterRequest, TokenResponse, UserResponse
from app.security import create_access_token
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


@router.post("/login", status_code=status.HTTP_200_OK, response_model=TokenResponse)
def login(
    body: LoginRequest, service: AuthService = Depends(get_auth_service)
) -> TokenResponse:
    user = service.login(body.email, body.password)
    settings = get_settings()
    token = create_access_token(
        user.id,
        user.role,
        secret=settings.jwt_secret,
        expires_in=timedelta(minutes=settings.jwt_expire_minutes),
        now=SystemClock().now(),
    )
    return TokenResponse(
        access_token=token,
        user=UserResponse.model_validate(user),
    )
