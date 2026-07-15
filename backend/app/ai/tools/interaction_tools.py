import json
from datetime import datetime

from app.database.database import SessionLocal
from app.enums import InteractionType, SentimentType
from app.repositories.hcp_repository import HCPRepository
from app.schemas.interaction import InteractionCreate
from app.services.interaction_service import InteractionService
from langchain.tools import tool


def get_db_objects():
    db = SessionLocal()
    service = InteractionService(db)
    hcp_repository = HCPRepository(db)
    return db, service, hcp_repository


def success_response(
    message: str,
    data: dict | None = None,
):
    return json.dumps(
        {
            "success": True,
            "message": message,
            "data": data or {},
        }
    )


def error_response(
    message: str,
):
    return json.dumps(
        {
            "success": False,
            "message": message,
        }
    )


@tool
def log_interaction(
    hcp_name: str,
    interaction_type: str,
    notes: str,
    sentiment: str = "NEUTRAL",
    brochure_shared: bool = False,
    follow_up_date: str | None = None,
) -> str:
    """
    Extract interaction from natural language.

    DO NOT save into database.

    Return structured JSON for frontend.
    """

    db = SessionLocal()

    try:

        repository = HCPRepository(db)

        hcps = repository.search(hcp_name)

        if not hcps:

            return json.dumps(
                {
                    "tool": "log_interaction",
                    "success": False,
                    "message": f"HCP '{hcp_name}' not found.",
                }
            )

        interaction_map = {
            "meeting": "Meeting",
            "visit": "Visit",
            "call": "Call",
            "email": "Email",
        }

        interaction_type = interaction_map.get(
            interaction_type.lower(),
            "Meeting",
        )

        now = datetime.now()

        hcp = hcps[0]

        return json.dumps(
            {
                "tool": "log_interaction",
                "success": True,
                "message": "Interaction extracted successfully.",
                "data": {

                    "hcp_id": hcp.id,

                    "hcp_name": f"{hcp.first_name} {hcp.last_name}",

                    "interaction_type": interaction_type,

                    "interaction_date": now.strftime("%Y-%m-%d"),

                    "interaction_time": now.strftime("%H:%M"),

                    "notes": notes,

                    "sentiment": sentiment.upper(),

                    "brochure_shared": brochure_shared,

                    "follow_up_date": follow_up_date,

                },
            }
        )

    except Exception as e:

        return json.dumps(
            {
                "tool": "log_interaction",
                "success": False,
                "message": str(e),
            }
        )

    finally:
        db.close()

@tool
def edit_interaction(
    interaction: dict,
    hcp_name: str | None = None,
    interaction_type: str | None = None,
    notes: str | None = None,
    sentiment: str | None = None,
    brochure_shared: bool | None = None,
    follow_up_date: str | None = None,
) -> str:
    """
    Update the extracted interaction.

    This tool DOES NOT save into the database.
    """

    updated = interaction.copy()

    if hcp_name is not None:
        updated["hcp_name"] = hcp_name

    if interaction_type is not None:

        interaction_map = {
            "meeting": "Meeting",
            "visit": "Visit",
            "call": "Call",
            "email": "Email",
        }

        updated["interaction_type"] = interaction_map.get(
            interaction_type.lower(),
            "Meeting",
        )

    if notes is not None:
        updated["notes"] = notes

    if sentiment is not None:
        updated["sentiment"] = sentiment.upper()

    if brochure_shared is not None:
        updated["brochure_shared"] = brochure_shared

    if follow_up_date is not None:
        updated["follow_up_date"] = follow_up_date

    return json.dumps(
        {
            "tool": "edit_interaction",
            "success": True,
            "message": "Interaction updated successfully.",
            "data": updated,
        }
    )


@tool
def clear_form() -> str:
    """Reset the interaction form."""

    return json.dumps(
        {
            "tool": "clear_form",
            "success": True,
            "message": "Form cleared successfully.",
            "data": {
                "hcp_id": None,
                "hcp_name": "",
                "interaction_type": "",
                "interaction_date": "",
                "interaction_time": "",
                "notes": "",
                "sentiment": "",
                "brochure_shared": False,
                "follow_up_date": None,
            },
        }
    )


@tool
def validate_data(
    interaction: dict,
) -> str:
    """Validate interaction before submission."""

    errors = []

    if not interaction.get("hcp_id"):
        errors.append("HCP is required.")

    if not interaction.get("interaction_type"):
        errors.append("Interaction Type is required.")

    if not interaction.get("notes"):
        errors.append("Notes are required.")

    if errors:

        return json.dumps(
            {
                "tool": "validate_data",
                "success": False,
                "message": "Validation failed.",
                "errors": errors,
            }
        )

    return json.dumps(
        {
            "tool": "validate_data",
            "success": True,
            "message": "Validation successful.",
            "data": interaction,
        }
    )


@tool
def submit_interaction(
    interaction: dict,
) -> str:
    """
    Save interaction into database.
    """

    db = SessionLocal()

    try:

        service = InteractionService(db)

        follow_up = None

        if interaction.get("follow_up_date"):

            follow_up = datetime.fromisoformat(
                interaction["follow_up_date"]
            )

        interaction_datetime = datetime.now()

        if (
            interaction.get("interaction_date")
            and interaction.get("interaction_time")
        ):

            interaction_datetime = datetime.fromisoformat(
                f"{interaction['interaction_date']}T{interaction['interaction_time']}:00"
            )

        new_interaction = InteractionCreate(
            hcp_id=interaction["hcp_id"],

            interaction_type=InteractionType(
                interaction["interaction_type"].upper()
            ),

            interaction_date=interaction_datetime,

            notes=interaction["notes"],

            sentiment=SentimentType(
                interaction["sentiment"].upper()
            ),

            follow_up_date=follow_up,
        )

        result = service.create_interaction(
            new_interaction,
            user_id=1,
        )

        return json.dumps(
            {
                "tool": "submit_interaction",
                "success": True,
                "message": "Interaction submitted successfully.",
                "data": {
                    "interaction_id": result.id,
                },
            }
        )

    except Exception as e:

        return json.dumps(
            {
                "tool": "submit_interaction",
                "success": False,
                "message": str(e),
            }
        )

    finally:
        db.close()