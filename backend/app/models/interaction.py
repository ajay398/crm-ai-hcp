from datetime import datetime

from sqlalchemy import DateTime, Enum, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.database import Base
from app.enums import InteractionType, SentimentType
from app.models.base_model import BaseModelMixin


class Interaction(Base, BaseModelMixin):
    __tablename__ = "interactions"

    id: Mapped[int] = mapped_column(primary_key=True)

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False,
    )

    hcp_id: Mapped[int] = mapped_column(
        ForeignKey("hcps.id"),
        nullable=False,
    )

    interaction_type: Mapped[InteractionType] = mapped_column(
        Enum(InteractionType),
        nullable=False,
    )

    interaction_date: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
    )

    notes: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )

    ai_summary: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    sentiment: Mapped[SentimentType | None] = mapped_column(
        Enum(SentimentType),
        nullable=True,
    )

    follow_up_date: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
    )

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