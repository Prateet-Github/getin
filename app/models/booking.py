import uuid
from datetime import datetime, timezone
from decimal import Decimal

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Numeric,
    String,
    UniqueConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base

class Booking(Base):
    __tablename__ = "bookings"

    __table_args__ = (
        CheckConstraint(
            "total_amount > 0",
            name="ck_booking_positive_total",
        ),
        CheckConstraint(
            "status IN ('CONFIRMED', 'CANCELLED')",
            name="ck_booking_status",
        ),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True,
        default=uuid.uuid4,
    )

    user_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey(
            "users.id",
            ondelete="RESTRICT",
            name="fk_bookings_user_id_users",
        ),
        nullable=False,
        index=True,
    )

    show_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey(
            "shows.id",
            ondelete="RESTRICT",
            name="fk_bookings_show_id_shows",
        ),
        nullable=False,
        index=True,
    )

    status: Mapped[str] = mapped_column(
        String(20),
        default="CONFIRMED",
        nullable=False,
    )

    total_amount: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),
        nullable=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    confirmed_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
    )


class BookingSeat(Base):
    __tablename__ = "booking_seats"

    __table_args__ = (
        UniqueConstraint(
            "booking_id",
            "show_seat_id",
            name="uq_booking_show_seat",
        ),
        CheckConstraint(
            "price > 0",
            name="ck_booking_seat_positive_price",
        ),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True,
        default=uuid.uuid4,
    )

    booking_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey(
            "bookings.id",
            ondelete="RESTRICT",
            name="fk_booking_seats_booking_id_bookings",
        ),
        nullable=False,
        index=True,
    )

    show_seat_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey(
            "show_seats.id",
            ondelete="RESTRICT",
            name="fk_booking_seats_show_seat_id_show_seats",
        ),
        nullable=False,
        index=True,
    )

    price: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),
        nullable=False,
    )