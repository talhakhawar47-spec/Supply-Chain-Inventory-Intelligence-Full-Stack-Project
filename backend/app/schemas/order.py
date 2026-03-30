"""Order schemas."""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict


class OrderBase(BaseModel):
    product_id: int
    supplier_id: int
    quantity: int


class OrderCreate(OrderBase):
    pass


class OrderUpdate(BaseModel):
    status: str


class OrderResponse(OrderBase):
    id: int
    user_id: int
    status: str
    created_at: datetime
    product_name: Optional[str] = None
    supplier_name: Optional[str] = None
    user_email: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)
