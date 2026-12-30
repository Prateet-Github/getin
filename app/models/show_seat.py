import uuid
from datetime import datetime, timezone
from decimal import Decimal

from sqlalchemy import (
    DateTime,
    Enum,
    ForeignKey,
    Numeric,
    UniqueConstraint,
    CheckConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base

import enum

class SeatStatus(str, enum.Enum):
    AVAILABLE = "available"
    LOCKED = "locked"
    BOOKED = "booked"


class ShowSeat(Base):
    __tablename__ = "show_seats"

    __table_args__ = (
    UniqueConstraint(
        "show_id",
        "seat_id",
        name="uq_show_seat",
    ),
    CheckConstraint(
        "price > 0",
        name="ck_show_seat_positive_price",
    ),
    CheckConstraint(
        """
        (
            status = 'LOCKED'
            AND locked_until IS NOT NULL
            AND locked_by IS NOT NULL
        )
        OR
        (
            status IN ('AVAILABLE', 'BOOKED')
            AND locked_until IS NULL
            AND locked_by IS NULL
        )
        """,
        name="ck_show_seat_lock_state",
    ),
)
    
    id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True,
        default=uuid.uuid4,
    )

    show_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("shows.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )

    seat_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("seats.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )

    price: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),
        nullable=False,
    )

    status: Mapped[SeatStatus] = mapped_column(
        Enum(SeatStatus, name="seat_status"),
        default=SeatStatus.AVAILABLE,
        nullable=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    locked_until: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    locked_by: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("users.id", ondelete="RESTRICT"),
        nullable=True,
    )