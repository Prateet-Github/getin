from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.controllers.seat import (
    hold_seats_controller,
    release_seats_controller,
)
from app.db.session import get_db
from app.api.dependencies import get_current_user
from app.models.user import User
from app.schemas.seat import (
    SeatHoldRequest,
    SeatHoldResponse,
    SeatReleaseRequest,
    SeatReleaseResponse,
)

router = APIRouter(prefix="/seats", tags=["Seats"])

@router.post("/hold", response_model=SeatHoldResponse)
def hold_seats(
    payload: SeatHoldRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return hold_seats_controller(
        db=db,
        payload=payload,
        user_id=current_user.id,
    )

@router.post("/release", response_model=SeatReleaseResponse)
def release_seats(
    payload: SeatReleaseRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return release_seats_controller(
        db=db,
        payload=payload,
        user_id=current_user.id,
    )