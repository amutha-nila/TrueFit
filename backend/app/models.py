import uuid
from sqlalchemy import String, Float, DateTime, ForeignKey, Text, UniqueConstraint, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column
from app.db import Base

class User(Base):
    __tablename__ = "users"
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email: Mapped[str] = mapped_column(String(320), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    created_at: Mapped[object] = mapped_column(DateTime(timezone=True), server_default=func.now())

class BodyProfile(Base):
    __tablename__ = "body_profiles"
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), index=True)
    name: Mapped[str] = mapped_column(String(80))
    height_cm: Mapped[float | None] = mapped_column(Float, nullable=True)

class Measurement(Base):
    __tablename__ = "measurements"
    __table_args__ = (UniqueConstraint("profile_id", "key", name="uq_profile_measurement"),)
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    profile_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("body_profiles.id", ondelete="CASCADE"), index=True)
    key: Mapped[str] = mapped_column(String(40))
    value_cm: Mapped[float] = mapped_column(Float)

class FitPreference(Base):
    __tablename__ = "fit_preferences"
    __table_args__ = (UniqueConstraint("profile_id", "category", name="uq_profile_category_preference"),)
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    profile_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("body_profiles.id", ondelete="CASCADE"), index=True)
    category: Mapped[str] = mapped_column(String(40))
    fit: Mapped[str] = mapped_column(String(20))

class Product(Base):
    __tablename__ = "products"
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    brand: Mapped[str] = mapped_column(String(120))
    name: Mapped[str] = mapped_column(String(180))
    category: Mapped[str] = mapped_column(String(40))
    subcategory: Mapped[str] = mapped_column(String(60))
    cut: Mapped[str] = mapped_column(String(30), default="regular")
    region: Mapped[str] = mapped_column(String(8), default="INT")
    source_status: Mapped[str] = mapped_column(String(30), default="unverified_demo")
    source_url: Mapped[str | None] = mapped_column(String(2048), nullable=True)

class SizeChartRow(Base):
    __tablename__ = "size_chart_rows"
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    product_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("products.id", ondelete="CASCADE"), index=True)
    size_label: Mapped[str] = mapped_column(String(20))
    chest_min_cm: Mapped[float | None] = mapped_column(Float)
    chest_max_cm: Mapped[float | None] = mapped_column(Float)
    waist_min_cm: Mapped[float | None] = mapped_column(Float)
    waist_max_cm: Mapped[float | None] = mapped_column(Float)
    hip_min_cm: Mapped[float | None] = mapped_column(Float)
    hip_max_cm: Mapped[float | None] = mapped_column(Float)
    measurement_basis: Mapped[str] = mapped_column(String(20), default="body")
    verified_at: Mapped[object | None] = mapped_column(DateTime(timezone=True), nullable=True)

class Recommendation(Base):
    __tablename__ = "recommendations"
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), index=True)
    profile_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("body_profiles.id", ondelete="CASCADE"))
    product_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("products.id"))
    body_size: Mapped[str | None] = mapped_column(String(20))
    preferred_size: Mapped[str | None] = mapped_column(String(20))
    status: Mapped[str] = mapped_column(String(30))
    explanation: Mapped[str] = mapped_column(Text)
    created_at: Mapped[object] = mapped_column(DateTime(timezone=True), server_default=func.now())

class FitFeedback(Base):
    __tablename__ = "fit_feedback"
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    recommendation_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("recommendations.id", ondelete="CASCADE"), index=True)
    user_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"))
    outcome: Mapped[str] = mapped_column(String(20))
    comment: Mapped[str | None] = mapped_column(String(500))
    created_at: Mapped[object] = mapped_column(DateTime(timezone=True), server_default=func.now())
