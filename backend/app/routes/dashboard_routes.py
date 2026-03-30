"""Dashboard and forecasting endpoints."""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.services.dashboard_service import DashboardService
from app.schemas.dashboard import DashboardStatsResponse, ForecastResponse
from app.utils.deps import get_current_user
from app.models.entities import User


router = APIRouter(prefix="/api/dashboard", tags=["Dashboard"])


@router.get("/stats", response_model=DashboardStatsResponse)
def get_stats(
    category: str | None = None,
    status: str | None = None,
    supplier_id: int | None = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get dashboard statistics."""
    return DashboardService.stats(db, category, status, supplier_id)


@router.get("/forecast/{product_id}", response_model=ForecastResponse)
def get_forecast(
    product_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get stock forecast for a product."""
    return DashboardService.stock_forecast(db, product_id)
