"""Authentication endpoints for signup and login."""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.services.auth_service import AuthService
from app.services.log_service import LogService
from app.schemas.user import UserCreate, UserResponse, LoginRequest, Token


router = APIRouter(prefix="/api/auth", tags=["Authentication"])


@router.post("/signup", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def signup(payload: UserCreate, db: Session = Depends(get_db)):
    """Register a new user and return user payload."""
    try:
        user = AuthService.signup(db, payload)
        LogService.create(db, user.id, "signup", f"User {user.email} signed up")
        return user
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc))


@router.post("/login", response_model=Token)
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    """Authenticate user and return JWT token."""
    try:
        token, user = AuthService.login(db, payload)
        LogService.create(db, user.id, "login", f"User {user.email} logged in")
        return {"access_token": token, "token_type": "bearer", "user": user}
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(exc))
