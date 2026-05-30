"""add content column to posts table

Revision ID: d63c63047a74
Revises: a8fda49f2b69
Create Date: 2026-05-30 14:45:39.833553

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'd63c63047a74'
down_revision: Union[str, Sequence[str], None] = 'a8fda49f2b69'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # हर कॉलम के लिए अलग से op.add_column लिखें
    #op.add_column('posts', sa.Column('published', sa.Boolean(), server_default='TRUE', nullable=False))
    #op.add_column('posts', sa.Column('created_at', sa.TIMESTAMP(timezone=True), nullable=False, server_default=sa.text('now()')))
    pass


def downgrade() -> None:
    op.drop_column('posts', 'content'),
    pass
