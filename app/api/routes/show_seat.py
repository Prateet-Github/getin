import uuid

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.controllers.seat import get_show_seats_controller
from app.db.session import get_db
from app.api.dependencies import get_current_user
from app.models.user import User
from app.schemas.seat import SeatAvailabilityResponse


router = APIRouter(tags=["Shows"])


@router.get(
    "/shows/{show_id}/seats",
    response_model=SeatAvailabilityResponse,
)
def get_show_seats(
    show_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_show_seats_controller(
        db=db,
        show_id=show_id,
    )