from sqlalchemy.orm import Session

from app.models.user import User


class UserRepository:
    """
    Repository class for User database operations.
    """

    @staticmethod
    def get_all(db: Session) -> list[User]:
        """
        Retrieve all users.
        """
        return db.query(User).all()

    @staticmethod
    def get_by_email(db: Session, email: str) -> User | None:
        """
        Retrieve a user by email.
        """
        return (
            db.query(User)
            .filter(User.email == email)
            .first()
        )

    @staticmethod
    def create(db: Session, user: User) -> User:
        """
        Save a new user to the database.
        """
        db.add(user)
        db.commit()
        db.refresh(user)
        return user