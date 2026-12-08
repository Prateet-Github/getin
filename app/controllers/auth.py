from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.core.tokens import create_access_token
from app.schemas.auth import UserLogin, UserRegister, UserResponse
from app.services.auth import authenticate_user, register_user


def register(db: Session, payload: UserRegister) -> UserResponse:
    try:
        user = register_user(db, payload)
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc),
        ) from exc

    return UserResponse.model_validate(user)


def login(db: Session, payload: UserLogin) -> dict:
    user = authenticate_user(
        db,
        email=str(payload.email),
        password=payload.password,
    )

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Account is inactive",
        )

    access_token = create_access_token(str(user.id))

    return {
        "access_token": access_token,
        "token_type": "bearer",
    }