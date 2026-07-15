from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.ai.services.ai_service import AIService
from app.database.database import get_db
from app.schemas.ai import ChatRequest

router = APIRouter(
    prefix="/ai",
    tags=["AI Assistant"],
)


@router.post("/chat")
def chat(
    request: ChatRequest,
    db: Session = Depends(get_db),
):

    service = AIService(db)

    return service.chat(request.message)