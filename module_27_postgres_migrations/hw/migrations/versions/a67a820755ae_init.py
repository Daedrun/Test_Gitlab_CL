"""init

Revision ID: a67a820755ae
Revises: 
Create Date: 2026-02-08 20:59:42.845113

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a67a820755ae'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        'coffee',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('title', sa.String(200), nullable=False),
        sa.Column('category', sa.String(200)),
        sa.Column('description', sa.String(200)),
        sa.Column('reviews', sa.ARRAY(sa.String)),
    )
    op.create_table(
        'users',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('name', sa.String(50), nullable=False),
        sa.Column('has_sale', sa.Boolean(), nullable=True),
        sa.Column('address', sa.JSON),
        sa.Column('coffee_id', sa.Integer, sa.ForeignKey('coffee.id'))
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table('users')
    op.drop_table('coffee')

