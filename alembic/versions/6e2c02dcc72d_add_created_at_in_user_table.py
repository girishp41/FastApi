"""add created_at in user table

Revision ID: 6e2c02dcc72d
Revises: 293fecb7974b
Create Date: 2026-05-30 15:30:26.043004

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '6e2c02dcc72d'
down_revision: Union[str, Sequence[str], None] = '293fecb7974b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('users', sa.Column('created_at', sa.DateTime(), nullable=True))   
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
