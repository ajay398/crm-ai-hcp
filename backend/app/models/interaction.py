from datetime import date

from sqlalchemy import Date, Enum, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.database import Base
from app.models.base_model import BaseModelMixin


class Interaction(Base, BaseModelMixin):
    __tablename__ = "interactions"

    id: Mapped[int] = mapped_column(primary_key=True)

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
    )

    hcp_id: Mapped[int] = mapped_column(
        ForeignKey("hcps.id"),
    )

    interaction_type: Mapped[str] = mapped_column(
        Enum(
            "VISIT",
            "CALL",
            "EMAIL",
            "CHAT",
            name="interaction_types",
        )
    )

    notes: Mapped[str] = mapped_column(Text)

    ai_summary: Mapped[str] = mapped_column(Text)

    sentiment: Mapped[str] = mapped_column(Text)

    follow_up_date: Mapped[date] = mapped_column(Date)

    user = relationship(
        "User",
        back_populates="interactions",
    )

    hcp = relationship(
        "HCP",
        back_populates="interactions",
    )

    interaction_products = relationship(
        "InteractionProduct",
        back_populates="interaction",
        cascade="all, delete-orphan",
    )