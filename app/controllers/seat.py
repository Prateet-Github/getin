from datetime import datetime, timezone
import uuid

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.schemas.seat import (
    SeatHoldRequest,
    SeatHoldResponse,
    SeatReleaseRequest,
    SeatReleaseResponse,
)
from app.services.seat import hold_seats, release_seats


def hold_seats_controller(
    db: Session,
    payload: SeatHoldRequest,
    user_id: uuid.UUID,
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


def release_seats_controller(
    db: Session,
    payload: SeatReleaseRequest,
    user_id: uuid.UUID,
) -> SeatReleaseResponse:

    try:
        seats = release_seats(
            db=db,
            show_id=payload.show_id,
            seat_ids=payload.seat_ids,
            user_id=user_id,
        )

        return SeatReleaseResponse(
            show_id=payload.show_id,
            seat_ids=[seat.seat_id for seat in seats],
            released_at=datetime.now(timezone.utc),
        )

    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc),
        ) from exc