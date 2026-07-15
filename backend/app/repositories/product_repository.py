from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from app.models.product import Product
from app.schemas.product import ProductUpdate


class ProductRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, product: Product) -> Product:
        self.db.add(product)
        self.db.commit()
        self.db.refresh(product)
        return product

    def get_by_id(self, product_id: int):
        stmt = select(Product).where(
            Product.id == product_id,
            Product.is_active.is_(True),
        )
        return self.db.execute(stmt).scalar_one_or_none()

    def get_by_name(self, name: str):
        stmt = select(Product).where(
            Product.name == name,
            Product.is_active.is_(True),
        )
        return self.db.execute(stmt).scalar_one_or_none()

    def get_all(
        self,
        page: int,
        size: int,
        search: str | None = None,
    ):
        stmt = select(Product).where(Product.is_active.is_(True))

        if search:
            stmt = stmt.where(
                or_(
                    Product.name.ilike(f"%{search}%"),
                    Product.brand.ilike(f"%{search}%"),
                    Product.category.ilike(f"%{search}%"),
                )
            )

        total = self.db.scalar(
            select(func.count()).select_from(stmt.subquery())
        )

        items = list(
            self.db.execute(
                stmt.offset((page - 1) * size).limit(size)
            ).scalars()
        )

        return items, total

    def update(self, product: Product, data: ProductUpdate):
        values = data.model_dump(exclude_unset=True)

        for key, value in values.items():
            setattr(product, key, value)

        self.db.commit()
        self.db.refresh(product)

        return product

    def delete(self, product: Product):
        product.is_active = False
        self.db.commit()