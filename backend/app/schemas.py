from pydantic import BaseModel, Field, ConfigDict
from typing import Literal
from uuid import UUID

class Credentials(BaseModel):
    email: str = Field(min_length=5, max_length=320)
    password: str = Field(min_length=12, max_length=128)

class ProfileCreate(BaseModel):
    name: str = Field(min_length=1, max_length=80)
    height_cm: float | None = Field(default=None, gt=50, lt=250)

class MeasurementInput(BaseModel):
    values_cm: dict[str, float]
    # Allowed keys are checked by endpoint; values are centimetres.

class PreferenceInput(BaseModel):
    category: str = Field(min_length=2, max_length=40)
    fit: Literal["snug", "regular", "slightly_loose", "loose", "oversized"]

class FeedbackInput(BaseModel):
    outcome: Literal["tight", "good", "loose"]
    comment: str | None = Field(default=None, max_length=500)

class ProductOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    brand: str
    name: str
    category: str
    subcategory: str
    cut: str
    region: str
    source_status: str

class RecommendInput(BaseModel):
    profile_id: UUID
    product_id: UUID
