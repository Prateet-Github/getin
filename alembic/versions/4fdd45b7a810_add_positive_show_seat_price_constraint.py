"""add positive show seat price constraint

Revision ID: 4fdd45b7a810
Revises: f68b55cde128
Create Date: 2026-12-28 23:28:30.907836

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '4fdd45b7a810'
down_revision: Union[str, Sequence[str], None] = 'f68b55cde128'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_check_constraint(
        "ck_show_seat_positive_price",
        "show_seats",
        "price > 0",
    )


def downgrade() -> None:
    op.drop_constraint(
        "ck_show_seat_positive_price",
        "show_seats",
        type_="check",
    )
