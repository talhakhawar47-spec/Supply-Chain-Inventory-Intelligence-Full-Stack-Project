"""Product and inventory service layer."""
from sqlalchemy.orm import Session
from sqlalchemy import asc, desc
from fastapi import HTTPException

from app.models.entities import Product, Inventory
from app.schemas.product import ProductCreate, ProductUpdate


class ProductService:
    @staticmethod
    def list_products(db: Session, page: int = 1, per_page: int = 10, search: str | None = None, sort: str = "desc"):
        query = db.query(Product)
        if search:
            query = query.filter(Product.name.ilike(f"%{search}%"))
        
        sort_col = Product.created_at.desc() if sort == "desc" else Product.created_at.asc()
        query = query.order_by(sort_col)
        
        total = query.count()
        items = query.offset((page - 1) * per_page).limit(per_page).all()
        return {"items": items, "total": total}

    @staticmethod
    def create_product(db: Session, payload: ProductCreate):
        product = Product(name=payload.name, category=payload.category, price=payload.price)
        db.add(product)
        db.flush()

        inventory = Inventory(product_id=product.id, quantity=payload.quantity, min_threshold=payload.min_threshold)
        db.add(inventory)
        db.commit()
        db.refresh(product)
        return product

    @staticmethod
    def update_product(db: Session, product_id: int, payload: ProductUpdate):
        product = db.query(Product).filter(Product.id == product_id).first()
        if not product:
            raise HTTPException(status_code=404, detail="Product not found")

        if payload.name is not None:
            product.name = payload.name
        if payload.category is not None:
            product.category = payload.category
        if payload.price is not None:
            product.price = payload.price

        if product.inventory:
            if payload.quantity is not None:
                product.inventory.quantity = payload.quantity
            if payload.min_threshold is not None:
                product.inventory.min_threshold = payload.min_threshold

        db.commit()
        db.refresh(product)
        return product

    @staticmethod
    def delete_product(db: Session, product_id: int):
        product = db.query(Product).filter(Product.id == product_id).first()
        if not product:
            raise HTTPException(status_code=404, detail="Product not found")
        db.delete(product)
        db.commit()

    @staticmethod
    def list_low_stock(db: Session):
        return db.query(Inventory).filter(Inventory.quantity < Inventory.min_threshold).all()
