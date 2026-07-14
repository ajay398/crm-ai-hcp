from sqlalchemy import Boolean, Enum, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.database import Base
from app.models.base_model import BaseModelMixin


class User(Base, BaseModelMixin):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)

    first_name: Mapped[str] = mapped_column(String(100))

    last_name: Mapped[str] = mapped_column(String(100))

    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        index=True,
    )

    password_hash: Mapped[str] = mapped_column(String(255))

    role: Mapped[str] = mapped_column(
        Enum(
            "ADMIN",
            "MANAGER",
            "SALES_REP",
            name="user_roles",
        )
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
    )

    interactions = relationship(
        "Interaction",
        back_populates="user",
    )