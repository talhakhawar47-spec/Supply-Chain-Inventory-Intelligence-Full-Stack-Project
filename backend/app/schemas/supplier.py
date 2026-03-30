"""Supplier schemas."""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict


class SupplierBase(BaseModel):
    name: str
    contact_info: str


class SupplierCreate(SupplierBase):
    pass


class SupplierUpdate(BaseModel):
    name: Optional[str] = None
    contact_info: Optional[str] = None


class SupplierResponse(SupplierBase):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
