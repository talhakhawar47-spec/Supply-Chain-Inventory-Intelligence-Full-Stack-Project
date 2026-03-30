"""Product and inventory endpoints."""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.services.product_service import ProductService
from app.services.log_service import LogService
from app.utils.deps import get_current_user, get_current_active_admin
from app.schemas.product import ProductCreate, ProductUpdate, ProductResponse, LowStockResponse
from app.schemas.pagination import PaginatedResponse
from app.models.entities import User


router = APIRouter(prefix="/api/products", tags=["Products"])


@router.get("", response_model=PaginatedResponse[ProductResponse])
def list_products(
    page: int = 1,
    per_page: int = 10,
    search: str | None = None,
    sort: str = "desc",
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """List all products with stock info."""
    return ProductService.list_products(db, page, per_page, search, sort)


@router.get("/low-stock", response_model=list[LowStockResponse])
def low_stock(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get products below minimum threshold."""
    rows = ProductService.list_low_stock(db)
    return rows


@router.post("", response_model=ProductResponse, status_code=201)
def create_product(
    payload: ProductCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_admin)
):
    """Create a new product (Admin only)."""
    product = ProductService.create_product(db, payload)
    LogService.create(db, current_user.id, "create_product", f"Created product {product.name}")
    return product


@router.put("/{product_id}", response_model=ProductResponse)
def update_product(
    product_id: int,
    payload: ProductUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_admin)
):
    """Update a product or inventory (Admin only)."""
    product = ProductService.update_product(db, product_id, payload)
    LogService.create(db, current_user.id, "update_product", f"Updated product {product.name}")
    return product


@router.delete("/{product_id}", status_code=200)
def delete_product(
    product_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_admin)
):
    """Delete a product and its inventory (Admin only)."""
    ProductService.delete_product(db, product_id)
    LogService.create(db, current_user.id, "delete_product", f"Deleted product id={product_id}")
    return {"message": "Product deleted"}
