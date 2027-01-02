import uuid

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.controllers.booking import (
    create_booking_controller,
    get_booking_controller,
    get_user_bookings_controller,
)
from app.db.session import get_db
from app.api.dependencies import get_current_user
from app.models.user import User
from app.schemas.booking import (
    BookingCreateRequest,
    BookingResponse,
)


router = APIRouter(
    prefix="/bookings",
    tags=["Bookings"],
)


@router.post(
    "",
    response_model=BookingResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_booking(
    payload: BookingCreateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return create_booking_controller(
        db=db,
        payload=payload,
        user_id=current_user.id,
    )


@router.get(
    "/me",
    response_model=list[BookingResponse],
)
def get_my_bookings(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_user_bookings_controller(
        db=db,
        user_id=current_user.id,
    )


@router.get(
    "/{booking_id}",
    response_model=BookingResponse,
)
def get_booking_details(
    booking_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_booking_controller(
        db=db,
        booking_id=booking_id,
        user_id=current_user.id,
    )