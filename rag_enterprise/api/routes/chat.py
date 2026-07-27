from fastapi import APIRouter, Depends

from rag_enterprise.api.dependencies import get_chat_service
from rag_enterprise.schemas.chat import QuestionRequest
from rag_enterprise.services.chat_service import ChatService

router = APIRouter()


@router.post("/chat")
async def ask_question(
    body: QuestionRequest,
    service: ChatService = Depends(get_chat_service),
):
    return await service.ask(
        body.conversation_id,
        body.question,
    )
