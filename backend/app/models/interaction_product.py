from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.database import Base


class InteractionProduct(Base):
    __tablename__ = "interaction_products"

    interaction_id: Mapped[int] = mapped_column(
        ForeignKey("interactions.id"),
        primary_key=True,
    )

    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.id"),
        primary_key=True,
    )

    interaction = relationship(
        "Interaction",
        back_populates="interaction_products",
    )

    product = relationship(
        "Product",
        back_populates="interaction_products",
    )