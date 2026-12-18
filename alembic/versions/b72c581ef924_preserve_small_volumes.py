"""Keep cubic meters precise for dimensions in hundredths of a centimeter."""

from alembic import op
import sqlalchemy as sa

from app.products.volume_schema import UPGRADE_VOLUME_SQL

revision = "b72c581ef924"
down_revision = ("fa4c6e8b1d2f", "a6b7c8d9e0f1")
branch_labels = None
depends_on = None

BILLING_COLUMNS = (
    ("charges", "total_m3"),
    ("charges", "accumulated_m3"),
    ("billing_documents", "accumulated_m3"),
)


def upgrade() -> None:
    op.execute(UPGRADE_VOLUME_SQL)


def downgrade() -> None:
    for table, column in BILLING_COLUMNS:
        op.alter_column(table, column, type_=sa.Numeric(14, 3))
    op.alter_column("products", "volume_m3", type_=sa.Numeric(12, 4))
