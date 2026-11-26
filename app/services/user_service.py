from sqlalchemy.orm import Session

from app.models.user import User
from app.repositories.user_repository import UserRepository


class UserService:

    def __init__(self):
        self.user_repository = UserRepository()

    def get_user(
        self,
        db: Session,
        user_id: int
    ) -> User | None:

        return self.user_repository.get_by_id(
            db,
            user_id
        )

    def get_all_users(
        self,
        db: Session
    ) -> list[User]:

        return self.user_repository.get_all(db)

    def update_user(
        self,
        db: Session,
        user_id: int,
        first_name: str | None = None,
        last_name: str | None = None,
        email: str | None = None
    ) -> User:

        user = self.user_repository.get_by_id(
            db,
            user_id
        )

        if not user:
            raise ValueError("User not found")

        if email and email != user.email:

            existing_user = self.user_repository.get_by_email(
                db,
                email
            )

            if existing_user:
                raise ValueError(
                    "Email is already registered"
                )

        if first_name is not None:
            user.first_name = first_name

        if last_name is not None:
            user.last_name = last_name

        if email is not None:
            user.email = email

        return self.user_repository.update(
            db,
            user
        )

    def delete_user(
        self,
        db: Session,
        user_id: int
    ) -> None:

        user = self.user_repository.get_by_id(
            db,
            user_id
        )

        if not user:
            raise ValueError("User not found")

        self.user_repository.delete(
            db,
            user
        )