"""Unit tests for order inventory side effects."""
from app import create_app
from app.config.settings import TestConfig
from app.config.extensions import db
from app.models import User, Product, Inventory, Supplier
from app.services.order_service import OrderService


def test_create_order_decrements_inventory():
    app = create_app(TestConfig)
    with app.app_context():
        db.drop_all()
        db.create_all()

        user = User(name="Admin", email="admin@test.com", role="admin")
        user.set_password("pass")
        product = Product(name="Widget", category="Tools", price=10)
        supplier = Supplier(name="Supplier", contact_info="contact")
        db.session.add_all([user, product, supplier])
        db.session.flush()
        db.session.add(Inventory(product_id=product.id, quantity=50, min_threshold=5))
        db.session.commit()

        OrderService.create_order(
            {"product_id": product.id, "user_id": user.id, "supplier_id": supplier.id, "quantity": 5, "status": "pending"}
        )

        inv = Inventory.query.filter_by(product_id=product.id).first()
        assert inv.quantity == 45
