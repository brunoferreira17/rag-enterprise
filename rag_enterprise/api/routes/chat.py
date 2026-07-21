from fastapi import APIRouter
from rag_enterprise.schemas.chat import QuestionRequest
from rag_enterprise.services.chat_service import ChatService

router = APIRouter()

@router.post("/chat")
async def ask_question(body: QuestionRequest):
    answer = ChatService.ask(body.question)
    return answer