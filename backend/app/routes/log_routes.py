"""Audit log endpoints."""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.services.log_service import LogService
from app.schemas.log import LogResponse
from app.schemas.pagination import PaginatedResponse
from app.utils.deps import get_current_active_admin
from app.models.entities import User


router = APIRouter(prefix="/api/logs", tags=["Logs"])


@router.get("", response_model=PaginatedResponse[LogResponse])
def list_logs(
    page: int = 1,
    per_page: int = 10,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_admin)
):
    """List system audit logs (Admin only)."""
    return LogService.list_paginated(db, page, per_page)
