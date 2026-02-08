"""merge_surname_patronymic

Revision ID: 83664a71ec39
Revises: 85056abf52d6
Create Date: 2026-02-08 21:12:36.017754

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '83664a71ec39'
down_revision: Union[str, Sequence[str], None] = '85056abf52d6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
