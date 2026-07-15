from datetime import datetime

from sqlalchemy.orm import Session

from app.enums import InteractionType
from app.exceptions import NotFoundError
from app.models.interaction import Interaction
from app.repositories.hcp_repository import HCPRepository
from app.repositories.interaction_repository import (
    InteractionRepository,
)
from app.schemas.interaction import (
    InteractionCreate,
    InteractionUpdate,
)


class InteractionService:

    def __init__(self, db: Session):
        self.repository = InteractionRepository(db)
        self.hcp_repository = HCPRepository(db)

    def create_interaction(
        self,
        data: InteractionCreate,
        user_id: int,
    ) -> Interaction:

        hcp = self.hcp_repository.get_by_id(data.hcp_id)

        if hcp is None:
            raise NotFoundError("HCP not found.")

        interaction = Interaction(
            **data.model_dump(),
            user_id=user_id,
        )

        return self.repository.create(interaction)

    def list_interactions(
        self,
        page: int,
        size: int,
        hcp_id: int | None = None,
        interaction_type: InteractionType | None = None,
        start_date: datetime | None = None,
        end_date: datetime | None = None,
    ):
        return self.repository.get_all(
            page=page,
            size=size,
            hcp_id=hcp_id,
            interaction_type=interaction_type,
            start_date=start_date,
            end_date=end_date,
        )

    def get_interaction(
        self,
        interaction_id: int,
    ) -> Interaction:

        interaction = self.repository.get_by_id(interaction_id)

        if interaction is None:
            raise NotFoundError("Interaction not found.")

        return interaction

    def update_interaction(
        self,
        interaction_id: int,
        data: InteractionUpdate,
    ) -> Interaction:

        interaction = self.get_interaction(interaction_id)

        return self.repository.update(
            interaction,
            data,
        )

    def delete_interaction(
        self,
        interaction_id: int,
    ) -> None:

        interaction = self.get_interaction(interaction_id)

        self.repository.delete(interaction)