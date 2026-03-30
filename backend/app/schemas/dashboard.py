"""Dashboard schemas."""
from typing import Dict, Any, List
from pydantic import BaseModel


class DashboardStatsResponse(BaseModel):
    total_products: int
    low_stock_count: int
    total_orders: int
    orders_by_status: List[Dict[str, Any]]


class ForecastResponse(BaseModel):
    product_id: int
    average_order_qty: float
    suggested_reorder: int
    message: str
