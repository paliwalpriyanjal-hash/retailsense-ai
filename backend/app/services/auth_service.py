from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.repositories.user_repository import UserRepository
from app.schemas.auth import LoginResponse
from app.security.jwt import create_access_token
from app.security.password import verify_password


class AuthService:

    @staticmethod
    def login(
        db: Session,
        email: str,
        password: str,
    ) -> LoginResponse:

        user = UserRepository.get_by_email(db, email)

        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password",
            )

        if not verify_password(
            password,
            user.password_hash,
        ):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password",
            )

        token = create_access_token(
            {
                "sub": str(user.id),
                "email": user.email,
            }
        )

        return LoginResponse(
            access_token=token,
            token_type="bearer",
        )