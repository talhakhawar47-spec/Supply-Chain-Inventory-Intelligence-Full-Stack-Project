"""Admin user management endpoints."""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.services.user_service import UserService
from app.services.log_service import LogService
from app.utils.deps import get_current_active_admin
from app.schemas.user import UserCreate, UserUpdate, UserResponse
from app.schemas.pagination import PaginatedResponse
from app.models.entities import User


router = APIRouter(prefix="/api/users", tags=["Users"])


@router.get("", response_model=PaginatedResponse[UserResponse])
def list_users(
    page: int = 1,
    per_page: int = 10,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_admin)
):
    """List all users (Admin only)."""
    return UserService.list_users(db, page, per_page)


@router.post("", response_model=UserResponse, status_code=201)
def create_user(
    payload: UserCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_admin)
):
    """Create a new user (Admin only)."""
    user = UserService.create_user(db, payload)
    LogService.create(db, current_user.id, "create_user", f"Created user {user.email}")
    return user


@router.put("/{user_id}", response_model=UserResponse)
def update_user(
    user_id: int,
    payload: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_admin)
):
    """Update an existing user (Admin only)."""
    user = UserService.update_user(db, user_id, payload)
    LogService.create(db, current_user.id, "update_user", f"Updated user {user.email}")
    return user


@router.delete("/{user_id}", status_code=200)
def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_admin)
):
    """Delete a user (Admin only)."""
    UserService.delete_user(db, user_id)
    LogService.create(db, current_user.id, "delete_user", f"Deleted user id={user_id}")
    return {"message": "User deleted"}
