"""add_initial_subjects

Revision ID: 0f2868329487
Revises: 11e1803057af
Create Date: 2025-11-11 13:30:27.458131

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0f2868329487'
down_revision: Union[str, Sequence[str], None] = '11e1803057af'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    subjects_table = sa.table("subjects", sa.column("name", sa.String))
    
    op.bulk_insert(subjects_table, [
        {"name": "Математика"},
        {"name": "Русский язык"},
        {"name": "Физика"},
        {"name": "Информатика"},
    ])


def downgrade() -> None:
    """Downgrade schema."""
    op.execute("DELETE FROM subjects")

