from sqlalchemy import and_, func, or_, select
from sqlalchemy.orm import Session

from app.models.hcp import HCP
from app.schemas.hcp import HCPUpdate


class HCPRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, hcp: HCP) -> HCP:
        self.db.add(hcp)
        self.db.commit()
        self.db.refresh(hcp)
        return hcp

    def get_by_id(
        self,
        hcp_id: int,
    ) -> HCP | None:

        stmt = select(HCP).where(
            HCP.id == hcp_id,
            HCP.is_active.is_(True),
        )

        return self.db.execute(
            stmt
        ).scalar_one_or_none()

    def get_all(
        self,
        page: int,
        size: int,
        search: str | None = None,
    ) -> tuple[list[HCP], int]:

        stmt = select(HCP).where(
            HCP.is_active.is_(True)
        )

        if search:
            stmt = stmt.where(
                or_(
                    HCP.first_name.ilike(f"%{search}%"),
                    HCP.last_name.ilike(f"%{search}%"),
                    HCP.specialty.ilike(f"%{search}%"),
                    HCP.city.ilike(f"%{search}%"),
                )
            )

        total = self.db.scalar(
            select(func.count()).select_from(
                stmt.subquery()
            )
        )

        stmt = (
            stmt.order_by(HCP.first_name)
            .offset((page - 1) * size)
            .limit(size)
        )

        items = list(
            self.db.execute(stmt).scalars().all()
        )

        return items, total

    def update(
        self,
        hcp: HCP,
        data: HCPUpdate,
    ) -> HCP:

        values = data.model_dump(
            exclude_unset=True
        )

        for key, value in values.items():
            setattr(hcp, key, value)

        self.db.commit()
        self.db.refresh(hcp)

        return hcp

    def delete(
        self,
        hcp: HCP,
    ) -> None:

        hcp.is_active = False
        self.db.commit()

    def search(
        self,
        query: str,
    ) -> list[HCP]:

        words = query.split()

        stmt = select(HCP).where(
            HCP.is_active.is_(True)
        )

        filters = []

        for word in words:
            filters.append(
                or_(
                    HCP.first_name.ilike(f"%{word}%"),
                    HCP.last_name.ilike(f"%{word}%"),
                    HCP.specialty.ilike(f"%{word}%"),
                    HCP.city.ilike(f"%{word}%"),
                    HCP.hospital.ilike(f"%{word}%"),
                )
            )

        stmt = stmt.where(
            and_(*filters)
        )

        stmt = stmt.order_by(
            HCP.first_name
        )

        return list(
            self.db.execute(stmt).scalars().all()
        )