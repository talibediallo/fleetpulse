"""create fleet schema

Revision ID: 8d74094dadba
Revises: 
Create Date: 2026-07-18 20:21:11.045115

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '8d74094dadba'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute("CREATE SCHEMA IF NOT EXISTS fleet")


def downgrade() -> None:
    op.execute("DROP SCHEMA IF EXISTS fleet CASCADE")