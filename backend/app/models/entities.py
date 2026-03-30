"""SQLAlchemy models representing core supply chain entities."""
from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, Text, Index
from sqlalchemy.orm import relationship
from passlib.context import CryptContext

from app.config.database import Base


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class TimestampMixin:
    """Reusable timestamp fields for models."""
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)


class User(Base, TimestampMixin):
    """System user model with role based access data."""
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String(120), nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    password = Column(String(255), nullable=False)
    role = Column(String(20), default="staff", nullable=False)

    orders = relationship("Order", back_populates="user", lazy=True)
    logs = relationship("Log", back_populates="user", lazy=True)

    def set_password(self, raw_password: str) -> None:
        """Hash plain password and store secure hash."""
        self.password = pwd_context.hash(raw_password)

    def check_password(self, raw_password: str) -> bool:
        """Compare raw password against stored hash."""
        return pwd_context.verify(raw_password, self.password)


class Product(Base, TimestampMixin):
    """Product model for stock keeping units."""
    __tablename__ = "products"

    id = Column(Integer, primary_key=True)
    name = Column(String(200), nullable=False)
    category = Column(String(100), nullable=False)
    price = Column(Float, nullable=False)

    inventory = relationship("Inventory", back_populates="product", uselist=False, cascade="all,delete")
    orders = relationship("Order", back_populates="product", lazy=True)


class Inventory(Base, TimestampMixin):
    """Inventory tracks stock and minimum threshold for each product."""
    __tablename__ = "inventory"

    id = Column(Integer, primary_key=True)
    product_id = Column(Integer, ForeignKey("products.id"), unique=True, nullable=False)
    quantity = Column(Integer, nullable=False, default=0)
    min_threshold = Column(Integer, nullable=False, default=5)

    product = relationship("Product", back_populates="inventory")


class Supplier(Base, TimestampMixin):
    """Supplier model for procurement source details."""
    __tablename__ = "suppliers"

    id = Column(Integer, primary_key=True)
    name = Column(String(200), nullable=False)
    contact_info = Column(Text, nullable=False)

    orders = relationship("Order", back_populates="supplier", lazy=True)


class Order(Base, TimestampMixin):
    """Order model used for stock movement and fulfillment flow."""
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    supplier_id = Column(Integer, ForeignKey("suppliers.id"), nullable=False)
    quantity = Column(Integer, nullable=False)
    status = Column(String(20), default="pending", nullable=False)

    product = relationship("Product", back_populates="orders")
    user = relationship("User", back_populates="orders")
    supplier = relationship("Supplier", back_populates="orders")


class Log(Base):
    """Audit trail model to capture critical system events."""
    __tablename__ = "logs"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    action = Column(String(120), nullable=False)
    description = Column(Text, nullable=False)
    timestamp = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)

    user = relationship("User", back_populates="logs")


# Indexes for performance on frequent search/filter columns.
Index("idx_product_name", Product.name)
Index("idx_order_status", Order.status)
Index("idx_supplier_name", Supplier.name)
