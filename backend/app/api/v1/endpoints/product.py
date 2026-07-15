from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.dependencies.auth import get_current_user
from app.schemas.common import ApiResponse
from app.schemas.product import (
    ProductCreate,
    ProductResponse,
    ProductUpdate,
)
from app.services.product_service import ProductService

router = APIRouter(
    prefix="/products",
    tags=["Products"],
)


@router.post(
    "",
    response_model=ApiResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_product(
    data: ProductCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):

    service = ProductService(db)

    product = service.create_product(data)

    return ApiResponse(
        success=True,
        message="Product created successfully.",
        data=ProductResponse.model_validate(product),
    )


@router.get(
    "",
    response_model=ApiResponse,
)
def get_products(
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    search: str | None = None,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):

    service = ProductService(db)

    items, total = service.list_products(
        page,
        size,
        search,
    )

    return ApiResponse(
        success=True,
        message="Products fetched successfully.",
        data={
            "items": [
                ProductResponse.model_validate(item)
                for item in items
            ],
            "page": page,
            "size": size,
            "total": total,
        },
    )


@router.get(
    "/{product_id}",
    response_model=ApiResponse,
)
def get_product(
    product_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):

    service = ProductService(db)

    product = service.get_product(product_id)

    return ApiResponse(
        success=True,
        message="Product fetched successfully.",
        data=ProductResponse.model_validate(product),
    )


@router.put(
    "/{product_id}",
    response_model=ApiResponse,
)
def update_product(
    product_id: int,
    data: ProductUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):

    service = ProductService(db)

    product = service.update_product(
        product_id,
        data,
    )

    return ApiResponse(
        success=True,
        message="Product updated successfully.",
        data=ProductResponse.model_validate(product),
    )


@router.delete(
    "/{product_id}",
    response_model=ApiResponse,
)
def delete_product(
    product_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):

    service = ProductService(db)

    service.delete_product(product_id)

    return ApiResponse(
        success=True,
        message="Product deleted successfully.",
    )