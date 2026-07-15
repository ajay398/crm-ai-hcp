from pydantic import BaseModel


class InteractionFormState(BaseModel):
    hcp_name: str | None = None

    hcp_id: int | None = None

    interaction_type: str | None = None

    interaction_date: str | None = None

    notes: str | None = None

    sentiment: str | None = None

    brochure_shared: bool = False

    follow_up_date: str | None = None