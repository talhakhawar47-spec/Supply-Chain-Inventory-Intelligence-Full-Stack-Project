"""Serialization helpers to map ORM objects to API-friendly dictionaries."""


def user_to_dict(user):
    return {
        "id": user.id,
        "name": user.name,
        "email": user.email,
        "role": user.role,
        "created_at": user.created_at.isoformat(),
    }


def product_to_dict(product):
    inv = product.inventory
    return {
        "id": product.id,
        "name": product.name,
        "category": product.category,
        "price": product.price,
        "created_at": product.created_at.isoformat(),
        "inventory": {
            "id": inv.id if inv else None,
            "quantity": inv.quantity if inv else 0,
            "min_threshold": inv.min_threshold if inv else 0,
        },
    }


def supplier_to_dict(supplier):
    return {
        "id": supplier.id,
        "name": supplier.name,
        "contact_info": supplier.contact_info,
        "created_at": supplier.created_at.isoformat(),
    }


def order_to_dict(order):
    return {
        "id": order.id,
        "product_id": order.product_id,
        "user_id": order.user_id,
        "supplier_id": order.supplier_id,
        "quantity": order.quantity,
        "status": order.status,
        "created_at": order.created_at.isoformat(),
    }


def log_to_dict(log):
    return {
        "id": log.id,
        "user_id": log.user_id,
        "action": log.action,
        "description": log.description,
        "timestamp": log.timestamp.isoformat(),
    }
