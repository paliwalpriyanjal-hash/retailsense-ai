from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate
from app.security.password import hash_password


class UserService:

    @staticmethod
    def create_user(db: Session, data: UserCreate) -> User:
        """
        Create a new user.
        """

        existing_user = UserRepository.get_by_email(
            db,
            data.email,
        )

        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already registered.",
            )

        new_user = User(
            full_name=data.full_name,
            email=data.email,
            password_hash=hash_password(data.password),
            role=data.role,
        )

        return UserRepository.create(
            db,
            new_user,
        )

    @staticmethod
    def get_users(db: Session):
        """
        Return all users.
        """
        return UserRepository.get_all(db)