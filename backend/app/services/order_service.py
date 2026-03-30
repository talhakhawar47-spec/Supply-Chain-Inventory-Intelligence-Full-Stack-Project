"""Order service applies inventory mutation business rules."""
from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.models.entities import Order, Inventory
from app.schemas.order import OrderCreate, OrderUpdate


class OrderService:
    """Order workflows with automatic stock updates."""

    @staticmethod
    def _apply_inventory_delta(db: Session, product_id: int, delta: int):
        inventory = db.query(Inventory).filter(Inventory.product_id == product_id).first()
        if not inventory:
            raise HTTPException(status_code=404, detail="Product inventory not found")
            
        new_quantity = inventory.quantity + delta
        if new_quantity < 0:
            raise HTTPException(status_code=400, detail="Insufficient inventory for this operation")
        inventory.quantity = new_quantity

    @staticmethod
    def list_orders(db: Session, page: int = 1, per_page: int = 10, status: str | None = None, supplier_id: int | None = None):
        query = db.query(Order)
        if status:
            query = query.filter(Order.status == status)
        if supplier_id:
            query = query.filter(Order.supplier_id == supplier_id)
            
        query = query.order_by(Order.created_at.desc())
        
        total = query.count()
        items = query.offset((page - 1) * per_page).limit(per_page).all()
        return {"items": items, "total": total}

    @staticmethod
    def create_order(db: Session, payload: OrderCreate, user_id: int):
        order = Order(
            product_id=payload.product_id,
            user_id=user_id,
            supplier_id=payload.supplier_id,
            quantity=payload.quantity,
            status="pending",
        )
        
        OrderService._apply_inventory_delta(db, order.product_id, -order.quantity)
        
        db.add(order)
        db.commit()
        db.refresh(order)
        return order

    @staticmethod
    def update_order(db: Session, order_id: int, payload: OrderUpdate):
        order = db.query(Order).filter(Order.id == order_id).first()
        if not order:
            raise HTTPException(status_code=404, detail="Order not found")

        old_effective = order.quantity if order.status in ["pending", "completed"] else 0
        new_status = payload.status
        
        if new_status and new_status != order.status:
            OrderService._apply_inventory_delta(db, order.product_id, old_effective)
            new_effective = order.quantity if new_status in ["pending", "completed"] else 0
            OrderService._apply_inventory_delta(db, order.product_id, -new_effective)
            order.status = new_status

        db.commit()
        db.refresh(order)
        return order

    @staticmethod
    def cancel_order(db: Session, order_id: int):
        order = db.query(Order).filter(Order.id == order_id).first()
        if not order:
            raise HTTPException(status_code=404, detail="Order not found")
            
        if order.status in ["pending", "completed"]:
            OrderService._apply_inventory_delta(db, order.product_id, order.quantity)
            
        order.status = "canceled"
        db.commit()
        db.refresh(order)
        return order
