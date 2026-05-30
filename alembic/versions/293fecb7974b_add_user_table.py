"""add user table

Revision ID: 293fecb7974b
Revises: 8a824d7a229c
Create Date: 2026-05-30 15:26:17.551302

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '293fecb7974b'
down_revision: Union[str, Sequence[str], None] = '8a824d7a229c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'users',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('email', sa.String(), nullable=False),
        sa.Column('password', sa.String(), nullable=False),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('email')
    )
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
