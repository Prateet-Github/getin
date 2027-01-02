from datetime import datetime, timedelta, timezone
import uuid

from sqlalchemy import select, update
from sqlalchemy.orm import Session

from app.models.show_seat import ShowSeat, SeatStatus

from sqlalchemy import select

from app.models.seat import Seat
from app.models.show import Show

def hold_seats(
    db: Session,
    show_id: uuid.UUID,
    seat_ids: list[uuid.UUID],
    user_id: uuid.UUID,
) -> list[ShowSeat]:

    if not seat_ids:
        raise ValueError("At least one seat must be selected")

    if len(seat_ids) != len(set(seat_ids)):
        raise ValueError("Duplicate seat IDs are not allowed")

    now = datetime.now(timezone.utc)
    locked_until = now + timedelta(minutes=5)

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
            if seat.status == SeatStatus.BOOKED:
                raise ValueError("One or more seats are already booked")

            if seat.status == SeatStatus.LOCKED:
                if seat.locked_until > now:
                    raise ValueError(
                        "One or more seats are currently held"
                    )

            seat.status = SeatStatus.LOCKED
            seat.locked_by = user_id
            seat.locked_until = locked_until

        db.commit()

        return seats

    except Exception:
        db.rollback()
        raise


def release_seats(
    db: Session,
    show_id: uuid.UUID,
    seat_ids: list[uuid.UUID],
    user_id: uuid.UUID,
) -> list[ShowSeat]:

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

            seat.status = SeatStatus.AVAILABLE
            seat.locked_by = None
            seat.locked_until = None

        db.commit()

        return seats

    except Exception:
        db.rollback()
        raise


def expire_seat_holds(db: Session) -> int:
    """
    Release all expired seat holds.

    Returns the number of expired holds released.
    """

    now = datetime.now(timezone.utc)

    try:
        result = db.execute(
            update(ShowSeat)
            .where(
                ShowSeat.status == SeatStatus.LOCKED,
                ShowSeat.locked_until <= now,
            )
            .values(
                status=SeatStatus.AVAILABLE,
                locked_by=None,
                locked_until=None,
            )
            .execution_options(synchronize_session=False)
        )

        expired_count = result.rowcount

        db.commit()

        return expired_count

    except Exception:
        db.rollback()
        raise

def get_show_seats(
    db: Session,
    show_id: uuid.UUID,
):
    show = db.get(Show, show_id)

    if show is None:
        raise ValueError("Show not found")

    seats = db.execute(
        select(ShowSeat, Seat)
        .join(Seat, ShowSeat.seat_id == Seat.id)
        .where(ShowSeat.show_id == show_id)
        .order_by(Seat.row, Seat.number)
    ).all()

    return seats    