"""Auth service for signup/login and JWT token generation."""
import jwt
from datetime import datetime, timedelta, timezone
from sqlalchemy.orm import Session
from passlib.context import CryptContext

from app.config.settings import settings
from app.models.entities import User
from app.schemas.user import UserCreate, LoginRequest


class AuthService:
    """Authentication workflow manager."""

    @staticmethod
    def create_access_token(data: dict, expires_delta: timedelta | None = None) -> str:
        to_encode = data.copy()
        if expires_delta:
            expire = datetime.now(timezone.utc) + expires_delta
        else:
            expire = datetime.now(timezone.utc) + timedelta(minutes=settings.JWT_ACCESS_TOKEN_EXPIRES_MINUTES)
        
        to_encode.update({"exp": expire})
        encoded_jwt = jwt.encode(to_encode, settings.JWT_SECRET_KEY, algorithm="HS256")
        return encoded_jwt

    @staticmethod
    def signup(db: Session, payload: UserCreate) -> User:
        """Register user with hashed password."""
        if db.query(User).filter_by(email=payload.email).first():
            raise ValueError("Email already exists")

        user = User(name=payload.name, email=payload.email, role=payload.role)
        user.set_password(payload.password)
        db.add(user)
        db.commit()
        db.refresh(user)
        return user

    @staticmethod
    def login(db: Session, payload: LoginRequest):
        """Validate credentials and return JWT token."""
        user = db.query(User).filter_by(email=payload.email).first()
        if not user or not user.check_password(payload.password):
            raise ValueError("Invalid credentials")

        token = AuthService.create_access_token(
            data={"sub": str(user.id), "role": user.role, "name": user.name}
        )
        return token, user
