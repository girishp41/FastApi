"""add content column

Revision ID: 8a824d7a229c
Revises: d63c63047a74
Create Date: 2026-05-30 14:59:16.755376

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '8a824d7a229c'
down_revision: Union[str, Sequence[str], None] = 'd63c63047a74'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('posts', sa.Column('content', sa.String(), nullable=False))
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
