from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from rag_enterprise.database.session import get_db
from rag_enterprise.repositories.conversation_repository import ConversationRepository
from rag_enterprise.repositories.message_repository import MessageRepository
from rag_enterprise.services.chat_service import ChatService


def get_conversation_repository(
    session: AsyncSession = Depends(get_db),
) -> ConversationRepository:
    return ConversationRepository(session)


def get_message_repository(
    session: AsyncSession = Depends(get_db),
) -> MessageRepository:
    return MessageRepository(session)


def get_chat_service(
    conversation_repository: ConversationRepository = Depends(get_conversation_repository),
    message_repository: MessageRepository = Depends(get_message_repository),
) -> ChatService:
    return ChatService(
        conversation_repository,
        message_repository,
    )
