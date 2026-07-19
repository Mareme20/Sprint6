"""baseline

Revision ID: 4290c918ba2b
Revises: 289ecade9612
Create Date: 2026-07-19 15:51:42.890721

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '4290c918ba2b'
down_revision: Union[str, Sequence[str], None] = '289ecade9612'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
