"""add seat hold fields and constraints

Revision ID: 025a04080012
Revises: 4fdd45b7a810
Create Date: 2026-12-29 13:34:14.723532

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '025a04080012'
down_revision: Union[str, Sequence[str], None] = '4fdd45b7a810'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        "show_seats",
        sa.Column("locked_until", sa.DateTime(timezone=True), nullable=True),
    )

    op.add_column(
        "show_seats",
        sa.Column("locked_by", sa.Uuid(), nullable=True),
    )

    op.create_foreign_key(
        "fk_show_seat_locked_by_users",
        "show_seats",
        "users",
        ["locked_by"],
        ["id"],
        ondelete="RESTRICT",
    )

    op.create_check_constraint(
        "ck_show_seat_lock_state",
        "show_seats",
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
    )


def downgrade() -> None:
    op.drop_constraint(
        "ck_show_seat_lock_state",
        "show_seats",
        type_="check",
    )

    op.drop_constraint(
        "fk_show_seat_locked_by_users",
        "show_seats",
        type_="foreignkey",
    )

    op.drop_column("show_seats", "locked_by")
    op.drop_column("show_seats", "locked_until")
