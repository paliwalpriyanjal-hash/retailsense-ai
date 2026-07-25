from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.dependencies.admin import require_admin
from app.models.user import User
from app.schemas.user import UserCreate
from app.services.user_service import UserService

router = APIRouter(
    prefix="/users",
    tags=["Users"],
)


@router.get("/")
def get_users(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin),
):
    """
    Get all users.
    Admin access required.
    """
    return UserService.get_users(db)


@router.post("/")
def create_user(
    user: UserCreate,
    db: Session = Depends(get_db),
):
    """
    Create a new user.
    Public endpoint.
    """
    return UserService.create_user(db, user)