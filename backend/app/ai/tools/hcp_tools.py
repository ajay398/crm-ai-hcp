import json

from langchain.tools import tool

from app.database.database import SessionLocal
from app.services.hcp_service import HCPService


@tool
def search_hcp(query: str) -> str:
    """
    Search healthcare professionals by
    name, specialty, city or hospital.
    """

    db = SessionLocal()

    try:

        query = (
            query.replace("doctor", "")
            .replace("physician", "")
            .replace("dr.", "")
            .replace("dr", "")
            .strip()
        )

        service = HCPService(db)

        hcps = service.search_hcps(query)

        if not hcps:

            return json.dumps(
                {
                    "tool": "search_hcp",
                    "success": False,
                    "message": "No HCP found.",
                    "data": [],
                }
            )

        results = []

        for hcp in hcps:

            results.append(
                {
                    "id": hcp.id,
                    "first_name": hcp.first_name,
                    "last_name": hcp.last_name,
                    "specialty": hcp.specialty,
                    "hospital": hcp.hospital,
                    "city": hcp.city,
                }
            )

        return json.dumps(
            {
                "tool": "search_hcp",
                "success": True,
                "message": "HCPs found successfully.",
                "data": results,
            }
        )

    except Exception as e:

        return json.dumps(
            {
                "tool": "search_hcp",
                "success": False,
                "message": str(e),
                "data": [],
            }
        )

    finally:

        db.close()