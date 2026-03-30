"""Supplier endpoints."""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.services.supplier_service import SupplierService
from app.services.log_service import LogService
from app.utils.deps import get_current_user, get_current_active_admin
from app.schemas.supplier import SupplierCreate, SupplierUpdate, SupplierResponse
from app.schemas.pagination import PaginatedResponse
from app.models.entities import User


router = APIRouter(prefix="/api/suppliers", tags=["Suppliers"])


@router.get("", response_model=PaginatedResponse[SupplierResponse])
def list_suppliers(
    page: int = 1,
    per_page: int = 10,
    search: str | None = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """List all suppliers."""
    return SupplierService.list_suppliers(db, page, per_page, search)


@router.post("", response_model=SupplierResponse, status_code=201)
def create_supplier(
    payload: SupplierCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_admin)
):
    """Create a new supplier (Admin only)."""
    supplier = SupplierService.create_supplier(db, payload)
    LogService.create(db, current_user.id, "create_supplier", f"Created supplier {supplier.name}")
    return supplier


@router.put("/{supplier_id}", response_model=SupplierResponse)
def update_supplier(
    supplier_id: int,
    payload: SupplierUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_admin)
):
    """Update an existing supplier (Admin only)."""
    supplier = SupplierService.update_supplier(db, supplier_id, payload)
    LogService.create(db, current_user.id, "update_supplier", f"Updated supplier {supplier.name}")
    return supplier


@router.delete("/{supplier_id}", status_code=200)
def delete_supplier(
    supplier_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_admin)
):
    """Delete a supplier (Admin only)."""
    SupplierService.delete_supplier(db, supplier_id)
    LogService.create(db, current_user.id, "delete_supplier", f"Deleted supplier id={supplier_id}")
    return {"message": "Supplier deleted"}
