from sqlalchemy.orm import Session

from app.exceptions import NotFoundError
from app.models.hcp import HCP
from app.repositories.hcp_repository import HCPRepository
from app.schemas.hcp import HCPCreate, HCPUpdate


class HCPService:

    def __init__(self, db: Session):
        self.repository = HCPRepository(db)

    def create_hcp(self, data: HCPCreate) -> HCP:
        hcp = HCP(**data.model_dump())
        return self.repository.create(hcp)

    def list_hcps(
        self,
        page: int,
        size: int,
        search: str | None,
    ):
        return self.repository.get_all(
            page,
            size,
            search,
        )

    def get_hcp(self, hcp_id: int):

        hcp = self.repository.get_by_id(hcp_id)

        if hcp is None:
            raise NotFoundError("HCP not found.")

        return hcp

    def update_hcp(
        self,
        hcp_id: int,
        data: HCPUpdate,
    ):

        hcp = self.get_hcp(hcp_id)

        return self.repository.update(hcp, data)

    def delete_hcp(self, hcp_id: int):

        hcp = self.get_hcp(hcp_id)

        self.repository.delete(hcp)

    def search_hcps(
        self,
        query: str,
    ):
        return self.repository.search(query)