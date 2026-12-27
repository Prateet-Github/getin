"""prevent overlapping shows

Revision ID: f68b55cde128
Revises: bd3f20cb1f7b
"""

from typing import Sequence, Union

from alembic import op


revision: str = "f68b55cde128"
down_revision: Union[str, Sequence[str], None] = "bd3f20cb1f7b"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Required for GiST equality comparisons on UUID columns.
    op.execute("CREATE EXTENSION IF NOT EXISTS btree_gist")

    # Ensure every show has a valid time range.
    op.create_check_constraint(
        "ck_show_valid_time",
        "shows",
        "end_time > start_time",
    )

    # Prevent overlapping shows on the same screen.
    op.execute("""
        ALTER TABLE shows
        ADD CONSTRAINT excl_show_screen_time
        EXCLUDE USING gist (
            screen_id WITH =,
            tstzrange(start_time, end_time, '[)') WITH &&
        )
    """)


def downgrade() -> None:
    op.execute("""
        ALTER TABLE shows
        DROP CONSTRAINT excl_show_screen_time
    """)

    op.drop_constraint(
        "ck_show_valid_time",
        "shows",
        type_="check",
    )

    # Intentionally keep btree_gist installed because
    # other database objects may depend on it.
