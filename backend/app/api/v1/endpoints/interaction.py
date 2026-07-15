from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from datetime import datetime

from app.enums import InteractionType

from app.database.database import get_db
from app.dependencies.auth import get_current_user
from app.schemas.common import ApiResponse
from app.schemas.interaction import (
    InteractionCreate,
    InteractionResponse,
    InteractionUpdate,
)
from app.services.interaction_service import InteractionService

router = APIRouter(
    prefix="/interactions",
    tags=["Interactions"],
)


@router.post(
    "",
    response_model=ApiResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_interaction(
    data: InteractionCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):

    service = InteractionService(db)

    interaction = service.create_interaction(
        data,
        current_user.id,
    )

    return ApiResponse(
        success=True,
        message="Interaction created successfully.",
        data=InteractionResponse.model_validate(
            interaction
        ),
    )


@router.get(
    "",
    response_model=ApiResponse,
)
def get_interactions(
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),

    hcp_id: int | None = None,

    interaction_type: InteractionType | None = None,

    start_date: datetime | None = None,

    end_date: datetime | None = None,

    db: Session = Depends(get_db),

    current_user=Depends(get_current_user),
):

    service = InteractionService(db)

    items, total = service.list_interactions(
        page,
        size,
        hcp_id,
        interaction_type,
        start_date,
        end_date,
    )

    return ApiResponse(
        success=True,
        message="Interactions fetched successfully.",
        data={
            "items": [
                InteractionResponse.model_validate(
                    item
                )
                for item in items
            ],
            "page": page,
            "size": size,
            "total": total,
        },
    )


@router.get("/{interaction_id}")
def get_interaction(
    interaction_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):

    service = InteractionService(db)

    interaction = service.get_interaction(
        interaction_id
    )

    return ApiResponse(
        success=True,
        message="Interaction fetched successfully.",
        data=InteractionResponse.model_validate(
            interaction
        ),
    )


@router.put("/{interaction_id}")
def update_interaction(
    interaction_id: int,
    data: InteractionUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):

    service = InteractionService(db)

    interaction = service.update_interaction(
        interaction_id,
        data,
    )

    return ApiResponse(
        success=True,
        message="Interaction updated successfully.",
        data=InteractionResponse.model_validate(
            interaction
        ),
    )


@router.delete("/{interaction_id}")
def delete_interaction(
    interaction_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):

    service = InteractionService(db)

    service.delete_interaction(
        interaction_id
    )

    return ApiResponse(
        success=True,
        message="Interaction deleted successfully.",
    )