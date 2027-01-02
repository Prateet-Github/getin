import uuid

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.schemas.booking import (
    BookingCreateRequest,
    BookingResponse,
    BookingSeatResponse,
)
from app.services.booking import (
    create_booking,
    get_booking,
    get_user_bookings,
)


def _build_booking_response(
    booking,
    booking_seats,
) -> BookingResponse:

    seats = [
        BookingSeatResponse(
            seat_id=seat.id,
            row=seat.row,
            number=seat.number,
            seat_type=seat.seat_type,
            price=booking_seat.price,
        )
        for booking_seat, seat in booking_seats
    ]

    return BookingResponse(
        id=booking.id,
        show_id=booking.show_id,
        status=booking.status,
        total_amount=booking.total_amount,
        created_at=booking.created_at,
        confirmed_at=booking.confirmed_at,
        seats=seats,
    )


def create_booking_controller(
    db: Session,
    payload: BookingCreateRequest,
    user_id: uuid.UUID,
) -> BookingResponse:

    try:
        booking = create_booking(
            db=db,
            show_id=payload.show_id,
            seat_ids=payload.seat_ids,
            user_id=user_id,
        )

        booking, seats = get_booking(
            db=db,
            booking_id=booking.id,
            user_id=user_id,
        )

        return _build_booking_response(booking, seats)

    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc),
        ) from exc


def get_booking_controller(
    db: Session,
    booking_id: uuid.UUID,
    user_id: uuid.UUID,
) -> BookingResponse:

    try:
        booking, seats = get_booking(
            db=db,
            booking_id=booking_id,
            user_id=user_id,
        )

        return _build_booking_response(booking, seats)

    except LookupError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        ) from exc


def get_user_bookings_controller(
    db: Session,
    user_id: uuid.UUID,
) -> list[BookingResponse]:

    bookings = get_user_bookings(
        db=db,
        user_id=user_id,
    )

    return [
        _build_booking_response(booking, seats)
        for booking, seats in bookings
    ]