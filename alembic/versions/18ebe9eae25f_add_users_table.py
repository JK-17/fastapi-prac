"""add users table

Revision ID: 18ebe9eae25f
Revises: e2897b8d4f99
Create Date: 2025-10-28 16:01:28.159436

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '18ebe9eae25f'
down_revision: Union[str, Sequence[str], None] = 'e2897b8d4f99'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        'users',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('email', sa.String(), nullable=False),
        sa.Column('password', sa.String(), nullable=False),
        sa.Column('created_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('email'),
    )

    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table('users')
    pass
