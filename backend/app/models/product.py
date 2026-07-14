from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.database import Base
from app.models.base_model import BaseModelMixin


class Product(Base, BaseModelMixin):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True)

    product_name: Mapped[str] = mapped_column(
        String(200),
        index=True,
    )

    category: Mapped[str] = mapped_column(String(100))

    description: Mapped[str] = mapped_column(Text)

    interaction_products = relationship(
        "InteractionProduct",
        back_populates="product",
    )