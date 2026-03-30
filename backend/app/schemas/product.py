"""Product schemas."""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict


class ProductBase(BaseModel):
    name: str
    category: str
    price: float


class ProductCreate(ProductBase):
    quantity: int = 0
    min_threshold: int = 5


class ProductUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    price: Optional[float] = None
    quantity: Optional[int] = None
    min_threshold: Optional[int] = None


class ProductResponse(ProductBase):
    id: int
    created_at: datetime
    quantity: int
    min_threshold: int

    model_config = ConfigDict(from_attributes=True)


class LowStockResponse(BaseModel):
    product_id: int
    quantity: int
    min_threshold: int
