from sqlalchemy.orm import Session

from app.exceptions import ConflictError, NotFoundError
from app.models.product import Product
from app.repositories.product_repository import ProductRepository
from app.schemas.product import ProductCreate, ProductUpdate


class ProductService:

    def __init__(self, db: Session):
        self.repository = ProductRepository(db)

    def create_product(self, data: ProductCreate):

        if self.repository.get_by_name(data.name):
            raise ConflictError("Product already exists.")

        product = Product(**data.model_dump())

        return self.repository.create(product)

    def list_products(
        self,
        page: int,
        size: int,
        search: str | None,
    ):
        return self.repository.get_all(page, size, search)

    def get_product(self, product_id: int):

        product = self.repository.get_by_id(product_id)

        if product is None:
            raise NotFoundError("Product not found.")

        return product

    def update_product(
        self,
        product_id: int,
        data: ProductUpdate,
    ):

        product = self.get_product(product_id)

        return self.repository.update(product, data)

    def delete_product(self, product_id: int):

        product = self.get_product(product_id)

        self.repository.delete(product)