"""Add opt name to user_input

Revision ID: 1f5c764c526f
Revises: 7da4de255f68
Create Date: 2025-07-24 08:56:46.704225

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '1f5c764c526f'
down_revision: Union[str, None] = '7da4de255f68'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('user_input', sa.Column('opt_name', sa.String(), nullable=False))


def downgrade() -> None:
    op.drop_column('user_input', 'opt_name')