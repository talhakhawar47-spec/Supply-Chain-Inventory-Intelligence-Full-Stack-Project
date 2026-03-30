"""Shared schemas for API responses and pagination."""
from typing import Generic, TypeVar, List
from pydantic import BaseModel, ConfigDict


T = TypeVar("T")


class PaginatedResponse(BaseModel, Generic[T]):
    items: List[T]
    total: int

    model_config = ConfigDict(from_attributes=True)
