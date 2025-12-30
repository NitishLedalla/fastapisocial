"""add content column to posts table

Revision ID: b142a58423d0
Revises: 9e339df945e4
Create Date: 2025-12-29 11:26:21.208625

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'b142a58423d0'
down_revision = '9e339df945e4'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column('posts', sa.Column('content', sa.String(), nullable=False))
    pass


def downgrade():
    op.drop_column('posts', 'content')
    pass