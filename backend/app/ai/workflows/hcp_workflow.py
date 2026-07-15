from app.services.hcp_service import HCPService


class HCPWorkflow:

    def __init__(self, db):
        self.service = HCPService(db)

    def execute(self, message: str):

        words = message.split()

        search_query = " ".join(words[-2:])

        hcps = self.service.search_hcps(
            search_query
        )

        if not hcps:
            return {
                "success": False,
                "message": "No HCP found."
            }

        hcp = hcps[0]

        return {
            "success": True,
            "data": {
                "id": hcp.id,
                "name": f"{hcp.first_name} {hcp.last_name}",
                "specialty": hcp.specialty,
                "hospital": hcp.hospital,
                "city": hcp.city,
            },
        }