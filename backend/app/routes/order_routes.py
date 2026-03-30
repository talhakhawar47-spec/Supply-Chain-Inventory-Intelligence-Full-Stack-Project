"""Order endpoints with automatic inventory updates."""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.services.order_service import OrderService
from app.services.log_service import LogService
from app.utils.deps import get_current_user, get_current_staff_or_admin
from app.schemas.order import OrderCreate, OrderUpdate, OrderResponse
from app.schemas.pagination import PaginatedResponse
from app.models.entities import User


router = APIRouter(prefix="/api/orders", tags=["Orders"])


@router.get("", response_model=PaginatedResponse[OrderResponse])
def list_orders(
    page: int = 1,
    per_page: int = 10,
    status: str | None = None,
    supplier_id: int | None = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """List all orders."""
    return OrderService.list_orders(db, page, per_page, status, supplier_id)


@router.post("", response_model=OrderResponse, status_code=201)
def create_order(
    payload: OrderCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_staff_or_admin)
):
    """Create a new order (Admin/Staff)."""
    order = OrderService.create_order(db, payload, current_user.id)
    LogService.create(db, current_user.id, "create_order", f"Created order id={order.id}")
    return order


@router.put("/{order_id}", response_model=OrderResponse)
def update_order(
    order_id: int,
    payload: OrderUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_staff_or_admin)
):
    """Update an order status (Admin/Staff)."""
    order = OrderService.update_order(db, order_id, payload)
    LogService.create(db, current_user.id, "update_order", f"Updated order id={order.id}")
    return order


@router.post("/{order_id}/cancel", response_model=OrderResponse)
def cancel_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_staff_or_admin)
):
    """Cancel an order (Admin/Staff)."""
    order = OrderService.cancel_order(db, order_id)
    LogService.create(db, current_user.id, "cancel_order", f"Canceled order id={order.id}")
    return order
