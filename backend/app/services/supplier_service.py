"""Service for supplier management."""
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException

from app.models.entities import Supplier
from app.schemas.supplier import SupplierCreate, SupplierUpdate


class SupplierService:
    @staticmethod
    def list_suppliers(db: Session, page: int, per_page: int, search: str | None = None):
        query = db.query(Supplier)
        if search:
            query = query.filter(Supplier.name.ilike(f"%{search}%"))
        
        query = query.order_by(Supplier.created_at.desc())
        
        total = query.count()
        items = query.offset((page - 1) * per_page).limit(per_page).all()
        return {"items": items, "total": total}

    @staticmethod
    def create_supplier(db: Session, payload: SupplierCreate) -> Supplier:
        supplier = Supplier(
            name=payload.name,
            contact_info=payload.contact_info
        )

        try:
            db.add(supplier)
            db.commit()
            db.refresh(supplier)
            return supplier
        except IntegrityError:
            db.rollback()
            raise HTTPException(status_code=409, detail="Could not create supplier due to database constraint")

    @staticmethod
    def update_supplier(db: Session, supplier_id: int, payload: SupplierUpdate) -> Supplier:
        supplier = db.query(Supplier).filter(Supplier.id == supplier_id).first()
        if not supplier:
            raise HTTPException(status_code=404, detail="Supplier not found")

        if payload.name is not None:
            supplier.name = payload.name
        if payload.contact_info is not None:
            supplier.contact_info = payload.contact_info

        try:
            db.commit()
            db.refresh(supplier)
            return supplier
        except IntegrityError:
            db.rollback()
            raise HTTPException(status_code=409, detail="Could not update supplier due to database constraint")

    @staticmethod
    def delete_supplier(db: Session, supplier_id: int) -> None:
        supplier = db.query(Supplier).filter(Supplier.id == supplier_id).first()
        if not supplier:
            raise HTTPException(status_code=404, detail="Supplier not found")

        try:
            db.delete(supplier)
            db.commit()
        except IntegrityError:
            db.rollback()
            raise HTTPException(status_code=409, detail="Cannot delete supplier; related records exist")
