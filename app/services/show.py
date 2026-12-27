from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.movie import Movie
from app.models.screen import Screen
from app.models.seat import Seat
from app.models.show import Show
from app.models.show_seat import ShowSeat, SeatStatus
from app.schemas.show import ShowCreate

from sqlalchemy.exc import IntegrityError

def create_show(db: Session, payload: ShowCreate) -> Show:
    movie = db.get(Movie, payload.movie_id)
    if movie is None:
        raise ValueError("Movie not found")

    screen = db.get(Screen, payload.screen_id)
    if screen is None:
        raise ValueError("Screen not found")

    if payload.start_time >= payload.end_time:
        raise ValueError("Show end time must be after start time")

    seats = db.scalars(
        select(Seat).where(Seat.screen_id == screen.id)
    ).all()

    if not seats:
        raise ValueError("Screen has no seats configured")

    show = Show(
        movie_id=movie.id,
        screen_id=screen.id,
        start_time=payload.start_time,
        end_time=payload.end_time,
    )

    try:
        db.add(show)
        db.flush()

        show_seats = [
            ShowSeat(
                show_id=show.id,
                seat_id=seat.id,
                price=Decimal(str(payload.seat_price)),
                status=SeatStatus.AVAILABLE,
            )
            for seat in seats
        ]

        db.add_all(show_seats)
        db.commit()

    except IntegrityError as exc:
        db.rollback()

        if getattr(exc.orig, "sqlstate", None) == "23P01":
            raise ValueError(
                "A show already exists on this screen during the selected time."
            ) from exc

        raise

    db.refresh(show)
    return show