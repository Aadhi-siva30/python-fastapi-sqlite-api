"""Pydantic request and response schemas."""
from pydantic import BaseModel, Field


class ItemCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    description: str | None = Field(default=None, max_length=500)
    quantity: int = Field(ge=0, le=1_000_000)
    price: float = Field(ge=0, le=1_000_000)


class ItemUpdate(ItemCreate):
    """Full replacement schema for PUT requests."""


class ItemRead(ItemCreate):
    id: int
