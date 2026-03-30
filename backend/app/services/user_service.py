"""Service for user management."""
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException

from app.models.entities import User
from app.schemas.user import UserCreate, UserUpdate


class UserService:
    @staticmethod
    def list_users(db: Session, page: int, per_page: int):
        total = db.query(User).count()
        items = db.query(User).order_by(User.id.desc()).offset((page - 1) * per_page).limit(per_page).all()
        return {"items": items, "total": total}

    @staticmethod
    def create_user(db: Session, payload: UserCreate) -> User:
        if db.query(User).filter_by(email=payload.email).first():
            raise HTTPException(status_code=409, detail=f"User with email {payload.email} already exists")

        user = User(
            name=payload.name,
            email=payload.email,
            role=payload.role
        )
        user.set_password(payload.password)

        try:
            db.add(user)
            db.commit()
            db.refresh(user)
            return user
        except IntegrityError:
            db.rollback()
            raise HTTPException(status_code=409, detail="Could not create user due to database constraint")

    @staticmethod
    def update_user(db: Session, user_id: int, payload: UserUpdate) -> User:
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        if payload.email and payload.email != user.email:
            if db.query(User).filter_by(email=payload.email).first():
                raise HTTPException(status_code=409, detail=f"User with email {payload.email} already exists")
            user.email = payload.email

        if payload.name:
            user.name = payload.name
        if payload.role:
            user.role = payload.role
        if payload.password:
            user.set_password(payload.password)

        try:
            db.commit()
            db.refresh(user)
            return user
        except IntegrityError:
            db.rollback()
            raise HTTPException(status_code=409, detail="Could not update user due to database constraint")

    @staticmethod
    def delete_user(db: Session, user_id: int) -> None:
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        try:
            db.delete(user)
            db.commit()
        except IntegrityError:
            db.rollback()
            raise HTTPException(status_code=409, detail="Cannot delete user; related records exist")
