from sqlalchemy.orm import Session

from app.core.security import (
    create_access_token,
    hash_password,
    verify_password,
)
from app.exceptions import (
    AuthenticationError,
    ConflictError,
)
from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate


class AuthService:
    def __init__(self, db: Session):
        self.repository = UserRepository(db)

    def register(self, user_data: UserCreate) -> User:
        """
        Register a new user.
        """

        if self.repository.exists(user_data.email):
            raise ConflictError("Email already registered.")

        user = User(
            first_name=user_data.first_name,
            last_name=user_data.last_name,
            email=user_data.email,
            password_hash=hash_password(user_data.password),
            role=user_data.role,
            is_active=True,
        )

        return self.repository.create(user)

    def login(
        self,
        email: str,
        password: str,
    ) -> tuple[User, str]:
        """
        Authenticate a user and return the user object
        along with a JWT access token.
        """

        user = self.repository.get_by_email(email)

        if user is None:
            raise AuthenticationError("Invalid email or password.")

        if not verify_password(password, user.password_hash):
            raise AuthenticationError("Invalid email or password.")

        token = create_access_token(user.email)

        return user, token