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

from datetime import datetime, timezone

from app.models.show_seat import SeatStatus
from app.schemas.seat import (
    SeatAvailabilityItem,
    SeatAvailabilityResponse,
)
from app.services.seat import get_show_seats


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

def get_show_seats_controller(
    db: Session,
    show_id: uuid.UUID,
) -> SeatAvailabilityResponse:

    try:
        seats = get_show_seats(
            db=db,
            show_id=show_id,
        )

        now = datetime.now(timezone.utc)

        available_seats = []

        for show_seat, seat in seats:
            effective_status = show_seat.status

            # Treat expired holds as available.
            if (
                show_seat.status == SeatStatus.LOCKED
                and show_seat.locked_until is not None
                and show_seat.locked_until <= now
            ):
                effective_status = SeatStatus.AVAILABLE

            available_seats.append(
                SeatAvailabilityItem(
                    seat_id=seat.id,
                    row=seat.row,
                    number=seat.number,
                    seat_type=seat.seat_type,
                    price=show_seat.price,
                    status=effective_status,
                    locked_until=(
                        show_seat.locked_until
                        if effective_status == SeatStatus.LOCKED
                        else None
                    ),
                )
            )

        return SeatAvailabilityResponse(
            show_id=show_id,
            seats=available_seats,
        )

    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        ) from exc    