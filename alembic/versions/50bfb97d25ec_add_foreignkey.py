"""add foreignkey

Revision ID: 50bfb97d25ec
Revises: 18ebe9eae25f
Create Date: 2025-10-28 16:07:07.176874

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '50bfb97d25ec'
down_revision: Union[str, Sequence[str], None] = '18ebe9eae25f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column(
        'posts',
        sa.Column('owner_id', sa.Integer(), nullable=False),
    )
    op.create_foreign_key(
        constraint_name='post_user_fk',
        source_table='posts',
        referent_table='users',
        local_cols=['owner_id'],
        remote_cols=['id'],
        ondelete='CASCADE'
    )
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_constraint('post_user_fk',
                       'posts',
                       )

    op.drop_column('posts', 'owner_id')
    pass
