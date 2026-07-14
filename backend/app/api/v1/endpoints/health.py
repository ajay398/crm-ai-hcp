from fastapi import APIRouter

from app.core.config import settings

router = APIRouter()


@router.get(
    "/health",
    summary="Health Check",
    tags=["Health"],
)
async def health_check():
    return {
        "status": "success",
        "message": f"{settings.APP_NAME} API is running",
        "version": settings.APP_VERSION,
    }