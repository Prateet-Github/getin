"""create bookings

Revision ID: 9f6c39f039c1
Revises: 025a04080012
Create Date: 2027-01-02 12:48:03.223591

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = '9f6c39f039c1'
down_revision: Union[str, Sequence[str], None] = '025a04080012'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
    op.create_table(
        "bookings",
        sa.Column(
            "id",
            postgresql.UUID(as_uuid=True),
            nullable=False,
        ),
        sa.Column(
            "user_id",
            postgresql.UUID(as_uuid=True),
            nullable=False,
        ),
        sa.Column(
            "show_id",
            postgresql.UUID(as_uuid=True),
            nullable=False,
        ),
        sa.Column(
            "status",
            sa.String(length=20),
            nullable=False,
        ),
        sa.Column(
            "total_amount",
            sa.Numeric(10, 2),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            nullable=False,
        ),
        sa.Column(
            "confirmed_at",
            sa.DateTime(timezone=True),
            nullable=False,
        ),
        sa.CheckConstraint(
            "total_amount > 0",
            name="ck_booking_positive_total",
        ),
        sa.CheckConstraint(
            "status IN ('CONFIRMED', 'CANCELLED')",
            name="ck_booking_status",
        ),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["users.id"],
            name="fk_bookings_user_id_users",
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["show_id"],
            ["shows.id"],
            name="fk_bookings_show_id_shows",
            ondelete="RESTRICT",
        ),
        sa.PrimaryKeyConstraint("id"),
    )

    op.create_index(
        "ix_bookings_user_id",
        "bookings",
        ["user_id"],
    )

    op.create_index(
        "ix_bookings_show_id",
        "bookings",
        ["show_id"],
    )

    op.create_table(
        "booking_seats",
        sa.Column(
            "id",
            postgresql.UUID(as_uuid=True),
            nullable=False,
        ),
        sa.Column(
            "booking_id",
            postgresql.UUID(as_uuid=True),
            nullable=False,
        ),
        sa.Column(
            "show_seat_id",
            postgresql.UUID(as_uuid=True),
            nullable=False,
        ),
        sa.Column(
            "price",
            sa.Numeric(10, 2),
            nullable=False,
        ),
        sa.CheckConstraint(
            "price > 0",
            name="ck_booking_seat_positive_price",
        ),
        sa.ForeignKeyConstraint(
            ["booking_id"],
            ["bookings.id"],
            name="fk_booking_seats_booking_id_bookings",
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["show_seat_id"],
            ["show_seats.id"],
            name="fk_booking_seats_show_seat_id_show_seats",
            ondelete="RESTRICT",
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint(
            "booking_id",
            "show_seat_id",
            name="uq_booking_show_seat",
        ),
    )

    op.create_index(
        "ix_booking_seats_booking_id",
        "booking_seats",
        ["booking_id"],
    )

    op.create_index(
        "ix_booking_seats_show_seat_id",
        "booking_seats",
        ["show_seat_id"],
    )


def downgrade() -> None:
    op.drop_index(
        "ix_booking_seats_show_seat_id",
        table_name="booking_seats",
    )

    op.drop_index(
        "ix_booking_seats_booking_id",
        table_name="booking_seats",
    )

    op.drop_table("booking_seats")

    op.drop_index(
        "ix_bookings_show_id",
        table_name="bookings",
    )

    op.drop_index(
        "ix_bookings_user_id",
        table_name="bookings",
    )

    op.drop_table("bookings")
