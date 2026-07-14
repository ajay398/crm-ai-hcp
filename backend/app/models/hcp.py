from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.database import Base
from app.models.base_model import BaseModelMixin


class HCP(Base, BaseModelMixin):
    __tablename__ = "hcps"

    id: Mapped[int] = mapped_column(primary_key=True)

    first_name: Mapped[str] = mapped_column(String(100))

    last_name: Mapped[str] = mapped_column(String(100))

    specialty: Mapped[str] = mapped_column(String(100))

    hospital: Mapped[str] = mapped_column(String(255))

    city: Mapped[str] = mapped_column(String(100))

    state: Mapped[str] = mapped_column(String(100))

    phone: Mapped[str] = mapped_column(String(20))

    email: Mapped[str] = mapped_column(String(255))

    interactions = relationship(
        "Interaction",
        back_populates="hcp",
    )