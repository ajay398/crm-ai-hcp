from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.enums import InteractionType, SentimentType


class InteractionBase(BaseModel):
    hcp_id: int

    interaction_type: InteractionType

    interaction_date: datetime

    notes: str = Field(
        min_length=5,
        max_length=5000,
    )

    sentiment: SentimentType | None = None

    follow_up_date: datetime | None = None


class InteractionCreate(InteractionBase):
    pass


class InteractionUpdate(BaseModel):
    interaction_type: InteractionType | None = None

    interaction_date: datetime | None = None

    notes: str | None = None

    sentiment: SentimentType | None = None

    follow_up_date: datetime | None = None


class InteractionResponse(InteractionBase):
    id: int

    user_id: int

    model_config = ConfigDict(
        from_attributes=True
    )