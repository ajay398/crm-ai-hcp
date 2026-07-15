class AIFormatter:

    @staticmethod
    def success(
        data,
    ):
        return {
            "success": True,
            "data": data,
        }

    @staticmethod
    def error(
        message: str,
    ):
        return {
            "success": False,
            "message": message,
        }