from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.schemas.seat import SeatHoldRequest, SeatHoldResponse
from app.services.seat import hold_seats

def hold_seats_controller(
    db: Session,
    payload: SeatHoldRequest,
    user_id,
) -> SeatHoldResponse:
    try:
        seats = hold_seats(
            db=db,
            show_id=payload.show_id,
            seat_ids=payload.seat_ids,
            user_id=user_id,
        )

        return SeatHoldResponse(
            show_id=payload.show_id,
            seat_ids=[seat.seat_id for seat in seats],
            locked_until=seats[0].locked_until,
        )

    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc),
        ) from exc