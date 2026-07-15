from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.dependencies.auth import get_current_user
from app.schemas.auth import (
    LoginRequest,
    TokenResponse,
)
from app.schemas.common import ApiResponse
from app.schemas.user import (
    UserCreate,
    UserResponse,
)
from app.services.auth_service import AuthService

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


@router.post(
    "/register",
    response_model=ApiResponse,
    status_code=status.HTTP_201_CREATED,
)
def register(
    user_data: UserCreate,
    db: Session = Depends(get_db),
):

    service = AuthService(db)

    user = service.register(user_data)

    return ApiResponse(
        success=True,
        message="User registered successfully.",
        data=UserResponse.model_validate(user),
    )


@router.post(
    "/login",
    response_model=ApiResponse,
)
def login(
    request: LoginRequest,
    db: Session = Depends(get_db),
):

    service = AuthService(db)

    user, token = service.login(
        request.email,
        request.password,
    )

    return ApiResponse(
        success=True,
        message="Login successful.",
        data=TokenResponse(
            access_token=token,
        ),
    )


@router.get(
    "/me",
    response_model=ApiResponse,
)
def me(
    current_user=Depends(get_current_user),
):

    return ApiResponse(
        success=True,
        message="Current user.",
        data=UserResponse.model_validate(current_user),
    )