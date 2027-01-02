import uuid
from datetime import datetime, timezone
from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.booking import Booking, BookingSeat
from app.models.seat import Seat
from app.models.show_seat import ShowSeat, SeatStatus

def create_booking(
    db: Session,
    show_id: uuid.UUID,
    seat_ids: list[uuid.UUID],
    user_id: uuid.UUID,
) -> Booking:

    if not seat_ids:
        raise ValueError("At least one seat must be selected")

    if len(seat_ids) != len(set(seat_ids)):
        raise ValueError("Duplicate seat IDs are not allowed")

    now = datetime.now(timezone.utc)

    try:
        seats = db.scalars(
            select(ShowSeat)
            .where(
                ShowSeat.show_id == show_id,
                ShowSeat.seat_id.in_(seat_ids),
            )
            .order_by(ShowSeat.seat_id)
            .with_for_update()
        ).all()

        if len(seats) != len(seat_ids):
            raise ValueError(
                "One or more seats do not exist for this show"
            )

        for seat in seats:
            if seat.status != SeatStatus.LOCKED:
                raise ValueError(
                    "One or more seats are not currently held"
                )

            if seat.locked_by != user_id:
                raise ValueError(
                    "One or more seats are not held by you"
                )

            if seat.locked_until is None or seat.locked_until <= now:
                raise ValueError(
                    "One or more seat holds have expired"
                )

        total_amount = sum(
            (seat.price for seat in seats),
            Decimal("0.00"),
        )

        booking = Booking(
            user_id=user_id,
            show_id=show_id,
            status="CONFIRMED",
            total_amount=total_amount,
            confirmed_at=now,
        )

        db.add(booking)
        db.flush()

        for seat in seats:
            booking_seat = BookingSeat(
                booking_id=booking.id,
                show_seat_id=seat.id,
                price=seat.price,
            )

            db.add(booking_seat)

            seat.status = SeatStatus.BOOKED
            seat.locked_by = None
            seat.locked_until = None

        db.commit()
        db.refresh(booking)

        return booking

    except Exception:
        db.rollback()
        raise


def _load_booking_seats(
    db: Session,
    booking_ids: list[uuid.UUID],
) -> dict[uuid.UUID, list[tuple[BookingSeat, Seat]]]:

    if not booking_ids:
        return {}

    rows = db.execute(
        select(BookingSeat, Seat)
        .join(
            ShowSeat,
            BookingSeat.show_seat_id == ShowSeat.id,
        )
        .join(
            Seat,
            ShowSeat.seat_id == Seat.id,
        )
        .where(
            BookingSeat.booking_id.in_(booking_ids)
        )
        .order_by(Seat.row, Seat.number)
    ).all()

    result: dict[
        uuid.UUID,
        list[tuple[BookingSeat, Seat]],
    ] = {}

    for booking_seat, seat in rows:
        result.setdefault(
            booking_seat.booking_id,
            [],
        ).append((booking_seat, seat))

    return result


def get_booking(
    db: Session,
    booking_id: uuid.UUID,
    user_id: uuid.UUID,
) -> tuple[Booking, list[tuple[BookingSeat, Seat]]]:

    booking = db.scalar(
        select(Booking).where(
            Booking.id == booking_id,
            Booking.user_id == user_id,
        )
    )

    if booking is None:
        raise LookupError("Booking not found")

    booking_seats = _load_booking_seats(
        db,
        [booking.id],
    )

    return booking, booking_seats.get(booking.id, [])


def get_user_bookings(
    db: Session,
    user_id: uuid.UUID,
) -> list[tuple[Booking, list[tuple[BookingSeat, Seat]]]]:

    bookings = db.scalars(
        select(Booking)
        .where(Booking.user_id == user_id)
        .order_by(Booking.created_at.desc())
    ).all()

    booking_seats = _load_booking_seats(
        db,
        [booking.id for booking in bookings],
    )

    return [
        (
            booking,
            booking_seats.get(booking.id, []),
        )
        for booking in bookings
    ]