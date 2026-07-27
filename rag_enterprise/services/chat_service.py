from uuid import UUID

from rag_enterprise.database.enums.message_role import MessageRole
from rag_enterprise.repositories.conversation_repository import ConversationRepository
from rag_enterprise.repositories.message_repository import MessageRepository


class ChatService:
    def __init__(
        self,
        conversation_repository: ConversationRepository,
        message_repository: MessageRepository,
    ):
        self.conversation_repository = conversation_repository
        self.message_repository = message_repository

    async def ask(self, conversation_id: UUID | None, question: str):

        if conversation_id is None:
            conversation = await self.conversation_repository.create()
            conversation_id = conversation.id

        await self.message_repository.create(conversation_id, MessageRole.USER, question)

        return {
            "conversation_id": conversation_id,
            "answer": "Message stored successfully.",
        }
