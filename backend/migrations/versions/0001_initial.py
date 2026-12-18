from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision = "0001_initial"
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table("users",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("email", sa.String(320), nullable=False),
        sa.Column("password_hash", sa.String(255), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.UniqueConstraint("email", name="uq_users_email"))
    op.create_table("body_profiles",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("user_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True),
        sa.Column("name", sa.String(80), nullable=False),
        sa.Column("height_cm", sa.Float(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False))
    op.create_table("measurements",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("profile_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("body_profiles.id", ondelete="CASCADE"), nullable=False, index=True),
        sa.Column("key", sa.String(40), nullable=False),
        sa.Column("value_cm", sa.Float(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.UniqueConstraint("profile_id", "key", name="uq_profile_measurement"))
    op.create_table("fit_preferences",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("profile_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("body_profiles.id", ondelete="CASCADE"), nullable=False, index=True),
        sa.Column("category", sa.String(40), nullable=False),
        sa.Column("fit", sa.String(20), nullable=False),
        sa.UniqueConstraint("profile_id", "category", name="uq_profile_category_preference"))
    op.create_table("products",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("brand", sa.String(120), nullable=False),
        sa.Column("name", sa.String(180), nullable=False),
        sa.Column("category", sa.String(40), nullable=False),
        sa.Column("subcategory", sa.String(60), nullable=False),
        sa.Column("cut", sa.String(30), nullable=False, server_default="regular"),
        sa.Column("region", sa.String(8), nullable=False, server_default="INT"),
        sa.Column("source_status", sa.String(30), nullable=False, server_default="unverified_demo"),
        sa.Column("source_url", sa.String(2048), nullable=True))
    op.create_table("size_chart_rows",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("product_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("products.id", ondelete="CASCADE"), nullable=False, index=True),
        sa.Column("size_label", sa.String(20), nullable=False),
        sa.Column("chest_min_cm", sa.Float(), nullable=True),
        sa.Column("chest_max_cm", sa.Float(), nullable=True),
        sa.Column("waist_min_cm", sa.Float(), nullable=True),
        sa.Column("waist_max_cm", sa.Float(), nullable=True),
        sa.Column("hip_min_cm", sa.Float(), nullable=True),
        sa.Column("hip_max_cm", sa.Float(), nullable=True),
        sa.Column("measurement_basis", sa.String(20), nullable=False, server_default="body"),
        sa.Column("verified_at", sa.DateTime(timezone=True), nullable=True))
    op.create_table("recommendations",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("user_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True),
        sa.Column("profile_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("body_profiles.id", ondelete="CASCADE"), nullable=False),
        sa.Column("product_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("products.id"), nullable=False),
        sa.Column("body_size", sa.String(20), nullable=True),
        sa.Column("preferred_size", sa.String(20), nullable=True),
        sa.Column("status", sa.String(30), nullable=False),
        sa.Column("explanation", sa.Text(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False))
    op.create_table("fit_feedback",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("recommendation_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("recommendations.id", ondelete="CASCADE"), nullable=False, index=True),
        sa.Column("user_id", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False),
        sa.Column("outcome", sa.String(20), nullable=False),
        sa.Column("comment", sa.String(500), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False))
    op.create_index("ix_products_category_subcategory", "products", ["category", "subcategory"])
    op.create_index("ix_chart_product_size", "size_chart_rows", ["product_id", "size_label"])

def downgrade():
    for table in ["fit_feedback", "recommendations", "size_chart_rows", "products", "fit_preferences", "measurements", "body_profiles", "users"]:
        op.drop_table(table)
