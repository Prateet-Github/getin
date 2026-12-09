from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.controllers import auth as auth_controller
from app.db.session import get_db
from app.schemas.auth import UserLogin, UserRegister, UserResponse

router = APIRouter()

@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
)
def register(
    payload: UserRegister,
    db: Session = Depends(get_db),
):
    return auth_controller.register(db, payload)


@router.post(
    "/login",
)
def login(
    payload: UserLogin,
    db: Session = Depends(get_db),
):
    return auth_controller.login(db, payload)