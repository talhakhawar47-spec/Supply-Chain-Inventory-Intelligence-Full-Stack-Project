"""Dashboard and lightweight forecasting service."""
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.entities import Product, Order, Inventory


class DashboardService:
    @staticmethod
    def stats(db: Session, category: str | None = None, status: str | None = None, supplier_id: int | None = None):
        """Return summary card values with optional filters."""
        product_query = db.query(Product)
        order_query = db.query(Order)

        if category:
            product_query = product_query.filter(Product.category == category)
            order_query = order_query.join(Product, Product.id == Order.product_id).filter(Product.category == category)
        if status:
            order_query = order_query.filter(Order.status == status)
        if supplier_id:
            order_query = order_query.filter(Order.supplier_id == supplier_id)

        low_stock = db.query(Inventory).filter(Inventory.quantity < Inventory.min_threshold).count()
        
        # Get orders grouped by status
        status_counts = db.query(
            Order.status, func.count(Order.id)
        ).group_by(Order.status).all()
        
        status_dict = [{"status": row[0], "count": row[1]} for row in status_counts]

        return {
            "total_products": product_query.count(),
            "total_orders": order_query.count(),
            "low_stock_count": low_stock,
            "orders_by_status": status_dict
        }

    @staticmethod
    def stock_forecast(db: Session, product_id: int):
        """Very simple forecast: average ordered qty x 2 as reorder suggestion."""
        avg_qty = (
            db.query(func.avg(Order.quantity))
            .filter(Order.product_id == product_id, Order.status.in_(["completed", "pending"]))
            .scalar()
        ) or 0
        
        suggestion = int(round(avg_qty * 2))
        return {
            "product_id": product_id,
            "average_order_qty": round(float(avg_qty), 2),
            "suggested_reorder": suggestion,
            "message": "Forecast based on historical demand."
        }
