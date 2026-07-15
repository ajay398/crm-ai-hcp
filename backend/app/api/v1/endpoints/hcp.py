from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.dependencies.auth import get_current_user
from app.schemas.common import ApiResponse
from app.schemas.hcp import (
    HCPCreate,
    HCPResponse,
    HCPUpdate,
)
from app.services.hcp_service import HCPService

router = APIRouter(
    prefix="/hcps",
    tags=["HCP"],
)


@router.post(
    "",
    response_model=ApiResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_hcp(
    data: HCPCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):

    service = HCPService(db)

    hcp = service.create_hcp(data)

    return ApiResponse(
        success=True,
        message="HCP created successfully.",
        data=HCPResponse.model_validate(hcp),
    )


@router.get(
    "",
    response_model=ApiResponse,
)
def get_hcps(
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    search: str | None = None,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):

    service = HCPService(db)

    items, total = service.list_hcps(
        page,
        size,
        search,
    )

    return ApiResponse(
        success=True,
        message="HCP list fetched successfully.",
        data={
            "items": [
                HCPResponse.model_validate(item)
                for item in items
            ],
            "page": page,
            "size": size,
            "total": total,
        },
    )


@router.get("/{hcp_id}", response_model=ApiResponse)
def get_hcp(
    hcp_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    service = HCPService(db)

    hcp = service.get_hcp(hcp_id)

    return ApiResponse(
        success=True,
        message="HCP fetched successfully.",
        data=HCPResponse.model_validate(hcp),
    )


@router.put("/{hcp_id}", response_model=ApiResponse)
def update_hcp(
    hcp_id: int,
    data: HCPUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    service = HCPService(db)

    hcp = service.update_hcp(hcp_id, data)

    return ApiResponse(
        success=True,
        message="HCP updated successfully.",
        data=HCPResponse.model_validate(hcp),
    )


@router.delete("/{hcp_id}", response_model=ApiResponse)
def delete_hcp(
    hcp_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    service = HCPService(db)

    service.delete_hcp(hcp_id)

    return ApiResponse(
        success=True,
        message="HCP deleted successfully.",
    )