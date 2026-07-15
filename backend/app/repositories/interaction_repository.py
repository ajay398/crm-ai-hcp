from datetime import datetime

from sqlalchemy import and_, func, select
from sqlalchemy.orm import Session

from app.enums import InteractionType
from app.models.interaction import Interaction
from app.schemas.interaction import InteractionUpdate


class InteractionRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, interaction: Interaction) -> Interaction:
        self.db.add(interaction)
        self.db.commit()
        self.db.refresh(interaction)
        return interaction

    def get_by_id(self, interaction_id: int):
        stmt = select(Interaction).where(
            Interaction.id == interaction_id
        )

        return self.db.execute(stmt).scalar_one_or_none()

    def get_all(
        self,
        page: int,
        size: int,
        hcp_id: int | None = None,
        interaction_type: InteractionType | None = None,
        start_date: datetime | None = None,
        end_date: datetime | None = None,
    ):

        stmt = select(Interaction)

        filters = []

        if hcp_id:
            filters.append(Interaction.hcp_id == hcp_id)

        if interaction_type:
            filters.append(
                Interaction.interaction_type == interaction_type
            )

        if start_date:
            filters.append(
                Interaction.interaction_date >= start_date
            )

        if end_date:
            filters.append(
                Interaction.interaction_date <= end_date
            )

        if filters:
            stmt = stmt.where(and_(*filters))

        total = self.db.scalar(
            select(func.count()).select_from(stmt.subquery())
        )

        stmt = (
            stmt.order_by(
                Interaction.interaction_date.desc()
            )
            .offset((page - 1) * size)
            .limit(size)
        )

        items = list(
            self.db.execute(stmt).scalars().all()
        )

        return items, total

    def update(
        self,
        interaction: Interaction,
        data: InteractionUpdate,
    ):

        values = data.model_dump(
            exclude_unset=True
        )

        for key, value in values.items():
            setattr(interaction, key, value)

        self.db.commit()
        self.db.refresh(interaction)

        return interaction

    def delete(
        self,
        interaction: Interaction,
    ):
        self.db.delete(interaction)
        self.db.commit()