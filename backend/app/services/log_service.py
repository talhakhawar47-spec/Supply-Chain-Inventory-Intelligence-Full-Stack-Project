"""Service for recording audit logs for business events."""
from sqlalchemy.orm import Session
from datetime import datetime, timezone

from app.models.entities import Log


class LogService:
    """Encapsulates log write/read operations."""

    @staticmethod
    def create(db: Session, user_id: int | None, action: str, description: str):
        """Persist a new audit log row."""
        log = Log(
            user_id=user_id,
            action=action,
            description=description,
            timestamp=datetime.now(timezone.utc)
        )
        db.add(log)
        db.commit()
        db.refresh(log)
        return log

    @staticmethod
    def list_paginated(db: Session, page: int = 1, per_page: int = 10):
        """Return paginated logs sorted by newest first."""
        query = db.query(Log).order_by(Log.timestamp.desc())
        total = query.count()
        items = query.offset((page - 1) * per_page).limit(per_page).all()
        return {"items": items, "total": total}
