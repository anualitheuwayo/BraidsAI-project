from sqlalchemy.orm import Session

from app.models.user import User
from app.schemas.user import UserCreate
from app.core.security import (
    hash_password,
    verify_password,
    create_access_token
)


class AuthService:

    def register(
        self,
        db: Session,
        user_data: UserCreate
    ) -> User:

        hashed_password = hash_password(
            user_data.password
        )

        user = User(
            first_name=user_data.first_name,
            last_name=user_data.last_name,
            email=user_data.email,
            password_hash=hashed_password
        )

        db.add(user)
        db.commit()
        db.refresh(user)

        return user

    def login(
        self,
        db: Session,
        email: str,
        password: str
    ) -> str:

        # 1. Find the user by email
        user = (
            db.query(User)
            .filter(User.email == email)
            .first()
        )

        # 2. Check whether the user exists
        if not user:
            raise ValueError("Invalid email or password")

        # 3. Verify the password
        password_is_valid = verify_password(
            password,
            user.password_hash
        )

        if not password_is_valid:
            raise ValueError("Invalid email or password")

        # 4. Create JWT token
        access_token = create_access_token(
            user.id
        )

        return access_token