"""add names for roles model

Revision ID: 268b085811ba
Revises: e9e970cb8525
Create Date: 2025-08-06 16:32:26.331724

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.sql import table, column


# revision identifiers, used by Alembic.
revision: str = "268b085811ba"
down_revision: Union[str, Sequence[str], None] = "e9e970cb8525"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    roles_table = table(
        "roles",
        column("id", sa.Integer),
        column("name", sa.String),
    )

    op.bulk_insert(
        roles_table,
        [
            {"id": 1, "name": "user"},
            {"id": 2, "name": "moderator"},
            {"id": 3, "name": "admin"},
            {"id": 4, "name": "super-admin"},
        ],
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.execute("delete from roles where id in(1, 2, 3, 4)")
