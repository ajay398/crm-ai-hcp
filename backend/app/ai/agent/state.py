from typing import Annotated, TypedDict

from langgraph.graph.message import add_messages


class CRMState(TypedDict):
    # Conversation
    messages: Annotated[list, add_messages]

    # Interaction form state
    hcp_name: str | None
    hcp_id: int | None
    interaction_type: str | None
    interaction_date: str | None
    notes: str | None
    sentiment: str | None
    brochure_shared: bool | None
    follow_up_date: str | None