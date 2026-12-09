"""Remember which run closed a breach and what it looked like before, so a simulated period can be undone

Revision ID: 0003
Revises: 0002
"""
from alembic import op
import sqlalchemy as sa

revision = "0003"
down_revision = "0002"
branch_labels = None
depends_on = None


def upgrade() -> None:
    with op.batch_alter_table("breaches", schema=None) as batch_op:
        batch_op.add_column(sa.Column("superseded_by_run_id", sa.Integer(), nullable=True))
        batch_op.add_column(sa.Column("status_before_supersede", sa.String(length=16), nullable=True))
        batch_op.add_column(sa.Column("notes_before_supersede", sa.Text(), nullable=True))
        batch_op.create_index(batch_op.f("ix_breaches_superseded_by_run_id"), ["superseded_by_run_id"], unique=False)


def downgrade() -> None:
    with op.batch_alter_table("breaches", schema=None) as batch_op:
        batch_op.drop_index(batch_op.f("ix_breaches_superseded_by_run_id"))
        batch_op.drop_column("notes_before_supersede")
        batch_op.drop_column("status_before_supersede")
        batch_op.drop_column("superseded_by_run_id")
